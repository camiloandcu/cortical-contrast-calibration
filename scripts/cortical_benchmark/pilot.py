"""Fixed A01–A04 technical pilot, with local budget and restart accounting."""

import fcntl
import hashlib
import json
import math
import os
import platform
import resource
import signal
from pathlib import Path
from statistics import median
from time import perf_counter, process_time, time

import numpy as np
import scipy

from .controls import source_checksums
from .design import REGIONAL_TARGETS, SHORT, WIDE, build_design, read_abide
from .generation import PILOT, ROOTS, create_scenario, derive_seed, fit_reference
from .inference import METHODS, bootstrap_intervals, bootstrap_study

CPU_BUDGET = 8 * 3600
RAM_LIMIT = 4 * 1024**3
REPLICATES = 30
BASE_B = 99
STABILITY_B = (499, 999)
PROTOCOL = "5a349d4"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_json(path, content):
    temporary = path.with_suffix(path.suffix + ".part")
    with temporary.open("w", encoding="utf-8") as stream:
        json.dump(content, stream, indent=2, sort_keys=True, allow_nan=False)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)


def manifest(source, regions, control_summary):
    scripts = Path(__file__).resolve().parent
    files = sorted(scripts.glob("*.py"))
    return dict(
        protocol_revision=PROTOCOL, input_sha256=source,
        implementation_sha256={path.name: digest(path) for path in files},
        runner_sha256=digest(scripts.parent / "run_cortical_pilot.py"),
        control_summary_sha256=digest(control_summary),
        versions=versions(),
        regions=regions, phase="pilot", root=ROOTS["pilot"], cells=PILOT,
        R=REPLICATES, B=BASE_B, stability_B=STABILITY_B, stability_replicate=1,
        cpu_seconds_limit=CPU_BUDGET, virtual_memory_cap_bytes=RAM_LIMIT,
        threads=1, budget_usd=0,
    )


def versions():
    return {"Python": platform.python_version(), "NumPy": np.__version__, "SciPy": scipy.__version__}


def load_state(output, configuration):
    configuration = json.loads(json.dumps(configuration))
    path = output / "state.json"
    if not path.exists():
        return dict(configuration=configuration, tasks={}, active=None,
                    cpu_seconds=0.0, peak_rss_mib=0.0, interruption_log=[])
    state = json.loads(path.read_text(encoding="utf-8"))
    if state["configuration"] != configuration:
        raise ValueError("Pilot checkpoint belongs to a different input or configuration")
    if state["active"]:
        raise ValueError("Previous worker ended without recording CPU usage. Reconcile "
                         f"the interrupted task {state['active']} before resuming.")
    for key, task in state["tasks"].items():
        if digest(output / f"{key}.npz") != task["checkpoint_sha256"]:
            raise ValueError(f"Pilot checkpoint failed integrity check: {key}")
    return state


def stop_on_signal(signum, _):
    raise KeyboardInterrupt(f"pilot interrupted by signal {signum}")


def impose_limits(previous_cpu, process_start):
    remaining = CPU_BUDGET - previous_cpu
    if remaining <= 0:
        raise ValueError("Pilot CPU budget exhausted")
    # Linux reports process CPU usage from process creation. The hard CPU
    # limit bounds overshoot to one accounting second after the soft signal.
    soft = max(1, math.ceil(process_start + remaining))
    _, hard_allowed = resource.getrlimit(resource.RLIMIT_CPU)
    hard = soft + 1 if hard_allowed == resource.RLIM_INFINITY else min(soft + 1, hard_allowed)
    resource.setrlimit(resource.RLIMIT_CPU, (min(soft, hard), hard))
    _, memory_allowed = resource.getrlimit(resource.RLIMIT_AS)
    cap = RAM_LIMIT if memory_allowed == resource.RLIM_INFINITY else min(RAM_LIMIT, memory_allowed)
    resource.setrlimit(resource.RLIMIT_AS, (cap, memory_allowed))
    signal.signal(signal.SIGXCPU, stop_on_signal)
    signal.signal(signal.SIGTERM, stop_on_signal)


def save_task(output, key, result, truth, boot_seed):
    path = output / f"{key}.npz"
    temporary = path.with_suffix(".part")
    with temporary.open("wb") as stream:
        np.savez_compressed(
            stream, truth=truth, bootstrap_seed_prefix=np.array(str(boot_seed)),
            observed_point=result.observed.point,
            observed_conventional=result.observed.conventional,
            observed_status=result.observed.status,
            observed_iterations=result.observed.iterations,
            observed_scale_bound_alert=result.observed.scale_bound_alert,
            observed_site_location=result.observed.site_location,
            observed_site_variance=result.observed.site_variance,
            bootstrap_plugin_truth=result.plugin_truth, bootstrap_points=result.points,
            bootstrap_status=result.status, bootstrap_iterations=result.iterations,
            bootstrap_scale_bound_alert=result.scale_bound_alert,
            bootstrap_site_location=result.site_location,
            bootstrap_site_variance=result.site_variance,
        )
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(path)
    return digest(path)


def summarize_task(result, sigma, primary):
    basic, corrected, valid = bootstrap_intervals(result.observed.point,
                                                   result.points[:BASE_B], result.plugin_truth)
    selected = np.asarray(primary)
    output = dict(
        bootstrap_attempts=0 if result.reference_failure else len(result.points),
        requested_B=len(result.points),
        reference_failure=result.reference_failure,
        prefix_valid_minimum=valid[:, :, selected].min(axis=(1, 2)).tolist(),
        observed_valid_primary=np.sum(result.observed.status[:, selected] == "ok", axis=1).tolist(),
        full_intervals_valid_primary=np.sum(np.isfinite(corrected[:, 0][:, :, selected, 0]),
                                           axis=(1, 2)).tolist(),
        basic_intervals_valid_primary=np.sum(np.isfinite(basic[:, 0][:, :, selected, 0]),
                                            axis=(1, 2)).tolist(),
        bootstrap_failure_counts=dict(zip(METHODS, result.failures)),
    )
    if len(result.points) == STABILITY_B[-1]:
        first = bootstrap_intervals(result.observed.point, result.points[:STABILITY_B[0]],
                                    result.plugin_truth)
        last = bootstrap_intervals(result.observed.point, result.points, result.plugin_truth)
        stability = {}
        for kind, old, new in zip(("basic", "plugin"), first[:2], last[:2]):
            changes = np.abs(old[:, :, :, selected] - new[:, :, :, selected]) / sigma[selected, None]
            stability[kind] = {
                "maximum_limit_change_sigma": [
                    [float(np.max(changes[i, j])) if np.isfinite(changes[i, j]).all() else None
                     for j in range(changes.shape[1])] for i in range(len(METHODS))
                ],
                "limits_above_0_05_sigma": int(np.sum(changes > .05)),
                "limits_unavailable": int(np.sum(~np.isfinite(changes))),
            }
        output["quantile_stability"] = stability
    return output


def summary(state):
    completed = state["tasks"]
    by_cell = {}
    for cell in PILOT:
        tasks = [task for name, task in completed.items() if name.startswith(cell)]
        nominal = [task["cpu_seconds"] for task in tasks if task["requested_B"] == BASE_B]
        by_cell[cell] = dict(
            completed=len(tasks), bootstrap_attempts=sum(task["bootstrap_attempts"] for task in tasks),
            reference_failures=sum(task["reference_failure"] is not None for task in tasks),
            nominal_task_cpu_median=median(nominal) if nominal else None,
            nominal_task_cpu_maximum=max(nominal) if nominal else None,
            stability=completed.get(f"{cell}-001", {}).get("quantile_stability"),
        )
    return dict(
        configuration=state["configuration"], methods=METHODS,
        completed=len(completed), planned=len(PILOT) * REPLICATES,
        cpu_seconds=state["cpu_seconds"], peak_rss_mib=state["peak_rss_mib"],
        interruptions=state["interruption_log"], by_cell=by_cell,
    )


def run(input_path, output, control_summary):
    # Reserve the lock before reading or changing any pilot checkpoints.
    process_start = 0
    output.mkdir(parents=True, exist_ok=True)
    with (output / "pilot.lock").open("a", encoding="utf-8") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        control = json.loads(control_summary.read_text(encoding="utf-8"))
        population, regions, outcomes, source = read_abide(input_path, outcomes=True)
        if (not control.get("accepted") or control.get("phase") != "control"
                or control.get("source_sha256") != source
                or control.get("protocol_revision") != PROTOCOL
                or control.get("core_sha256") != source_checksums()
                or control.get("versions") != versions()
                or not control.get("generator", {}).get("upstream_comparison")):
            raise ValueError("Pilot requires the accepted SD3 control results for the same input")
        state = load_state(output, manifest(source, regions, control_summary))
        previous_cpu = state["cpu_seconds"]
        if len(state["tasks"]) == len(PILOT) * REPLICATES:
            write_json(output / "summary.json", summary(state))
            return
        impose_limits(previous_cpu, process_start)
        path = output / "state.json"
        try:
            observed = build_design(population, (WIDE, SHORT))
            reference, fitted = fit_reference(observed, outcomes)
            residuals = (outcomes - fitted.mean) / reference.relative_scale[observed.sites]
            primary = [regions.index(name) for name in REGIONAL_TARGETS]
            for cell in PILOT:
                scenario = create_scenario(cell, "pilot", observed, population, reference, residuals)
                for replicate in range(1, REPLICATES + 1):
                    key = f"{cell}-{replicate:03d}"
                    if key in state["tasks"]:
                        continue
                    if previous_cpu + process_time() - process_start >= CPU_BUDGET:
                        raise KeyboardInterrupt("pilot CPU budget exhausted")
                    state["active"] = {"key": key, "started_unix": time(),
                                       "process_cpu_at_start": process_time()}
                    write_json(path, state)
                    cpu_start = process_time()
                    wall_start = perf_counter()
                    samples = STABILITY_B[-1] if replicate == 1 else BASE_B
                    result = bootstrap_study(scenario.design, scenario.draw(replicate),
                                             "pilot", cell, replicate, samples)
                    record = summarize_task(result, reference.sigma, primary)
                    record["checkpoint_sha256"] = save_task(
                        output, key, result, scenario.truth(),
                        derive_seed("pilot", cell, replicate, 1, "bootstrap-error"))
                    record.update(cpu_seconds=process_time() - cpu_start,
                                  wall_seconds=perf_counter() - wall_start,
                                  outer_seed=str(derive_seed("pilot", cell, replicate, 0, "outer-error")))
                    state["tasks"][key] = record
                    state["active"] = None
                    state["cpu_seconds"] = previous_cpu + process_time() - process_start
                    state["peak_rss_mib"] = max(state["peak_rss_mib"],
                                                 resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
                    write_json(path, state)
                    print(f"{key}: {record['bootstrap_attempts']}/{samples} bootstrap draws; "
                          f"{len(state['tasks'])}/{len(PILOT)*REPLICATES} studies", flush=True)
        except (Exception, KeyboardInterrupt) as error:
            state["interruption_log"].append({
                "active": state["active"], "ended_unix": time(), "reason": type(error).__name__,
                "session_cpu_seconds": process_time() - process_start,
            })
            raise
        finally:
            state["active"] = None
            state["cpu_seconds"] = previous_cpu + process_time() - process_start
            state["peak_rss_mib"] = max(state["peak_rss_mib"],
                                         resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024)
            write_json(path, state)
            write_json(output / "summary.json", summary(state))
