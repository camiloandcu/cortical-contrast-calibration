"""Recompute SD5 technical evidence from the completed local pilot."""

import argparse
import json
from collections import Counter
from hashlib import file_digest, sha256
from pathlib import Path
from sys import path

import numpy as np

if __package__ in (None, ""):
    path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.cortical_benchmark.design import REGIONAL_TARGETS
from scripts.cortical_benchmark.inference import METHODS, bootstrap_intervals
from scripts.cortical_benchmark.pilot import (
    BASE_B, PILOT, REPLICATES, STABILITY_B, load_state, write_json,
)


def maximum(values):
    finite = values[np.isfinite(values)]
    return float(finite.max()) if finite.size else None


def stability(estimate, points, plugin, sigma, primary):
    first = bootstrap_intervals(estimate, points[:STABILITY_B[0]], plugin)
    last = bootstrap_intervals(estimate, points[:STABILITY_B[1]], plugin)
    scale = sigma[primary]
    report = {}
    for variant, old, new in zip(("basic", "plugin"), first[:2], last[:2]):
        old, new = old[:, :, :, primary, :], new[:, :, :, primary, :]
        shifts = np.abs(old - new) / scale[:, None]
        widths = np.abs((new[..., 1] - new[..., 0]) - (old[..., 1] - old[..., 0])) / scale
        report[variant] = {
            method: {
                level: dict(
                    maximum_endpoint_shift_sigma=maximum(shifts[i, j]),
                    endpoint_shifts_above_0_05_sigma=int(np.sum(shifts[i, j] > 0.05)),
                    endpoints_unavailable=int(np.sum(~np.isfinite(shifts[i, j]))),
                    maximum_width_shift_sigma=maximum(widths[i, j]),
                )
                for j, level in enumerate(("pointwise", "bonferroni"))
            }
            for i, method in enumerate(METHODS)
        }
    return report


def compute(output, controls):
    state_file = output / "state.json"
    recorded = json.loads(state_file.read_text(encoding="utf-8"))
    state = load_state(output, recorded["configuration"])
    manifest = state["configuration"]
    with (controls / "summary.json").open("rb") as stream:
        if file_digest(stream, "sha256").hexdigest() != manifest["control_summary_sha256"]:
            raise ValueError("Control directory does not match pilot provenance")
    control = json.loads((controls / "summary.json").read_text(encoding="utf-8"))
    primary = [manifest["regions"].index(name) for name in REGIONAL_TARGETS]
    with np.load(controls / "local_reference_parameters.npz") as reference:
        sigma = reference["reference_sigma"]
        factor = reference["reference_factor"]
    if (sha256(factor.astype("<f8").tobytes()).hexdigest()
            != control["generator"]["reference_factor_sha256"]
            or not np.allclose(np.linalg.norm(factor, axis=1), sigma, rtol=1e-12, atol=0)):
        raise ValueError("Reference factor or regional scales failed integrity check")
    expected = {f"{cell}-{rep:03d}" for cell in PILOT for rep in range(1, REPLICATES + 1)}
    if set(state["tasks"]) != expected:
        raise ValueError("Pilot must contain all 120 studies")
    per_cell = {}
    for cell in PILOT:
        conventional = Counter()
        by_prefix = {size: [Counter() for _ in METHODS] for size in (BASE_B, *STABILITY_B)}
        intervals_missing = Counter()
        timings = {}
        measures = {}
        for replicate in range(1, REPLICATES + 1):
            key = f"{cell}-{replicate:03d}"
            record = state["tasks"][key]
            timings[replicate] = record["cpu_seconds"]
            with np.load(output / f"{key}.npz") as fit:
                codes = fit["bootstrap_status"]
                points = fit["bootstrap_points"]
                estimate = fit["observed_point"]
                plugin = fit["bootstrap_plugin_truth"]
                draws = STABILITY_B[-1] if replicate == 1 else BASE_B
                if record["requested_B"] != draws or len(codes) != draws or len(points) != draws:
                    raise ValueError(f"Unexpected bootstrap denominator in {key}")
                for method, status in zip(METHODS, fit["observed_status"]):
                    conventional[method] += int(np.sum(status != "ok"))
                for size, counts in by_prefix.items():
                    if size <= len(codes):
                        for index, method in enumerate(METHODS):
                            counts[index].update(codes[:size, index].ravel())
                valid = bootstrap_intervals(estimate, points[:BASE_B], plugin)[2]
                for method, n in zip(METHODS, valid[:, :, primary]):
                    intervals_missing[method] += int(np.sum(n * 100 < 95 * BASE_B))
                if replicate == 1:
                    measures = stability(estimate, points, plugin, sigma, primary)
        per_cell[cell] = dict(
            observations=REPLICATES,
            primary_regions=REGIONAL_TARGETS,
            external_failed_region_fits=dict(conventional),
            bootstrap_status_by_prefix={size: dict(zip(METHODS, counts))
                                        for size, counts in by_prefix.items()},
            primary_endpoints_below_valid_draw_threshold=dict(intervals_missing),
            nominal_max_task_cpu_seconds=max(timings[i] for i in timings if i != 1),
            stability_task_cpu_seconds=timings[1],
            stability=measures,
        )
    return dict(
        studies=len(state["tasks"]), seconds_cpu=state["cpu_seconds"],
        task_seconds_wall_sum=sum(task["wall_seconds"] for task in state["tasks"].values()),
        peak_rss_mib=state["peak_rss_mib"], interruptions=state["interruption_log"],
        bootstrap_attempts=sum(task["bootstrap_attempts"] for task in state["tasks"].values()),
        per_cell=per_cell, root=manifest["root"], budget_usd=manifest["budget_usd"],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls", type=Path, required=True)
    parser.add_argument("--pilot", type=Path, default=Path("data/derived/cortical-pilot"))
    args = parser.parse_args()
    report = compute(args.pilot, args.controls)
    write_json(args.pilot / "technical-evidence.json", report)
    print(f"{report['studies']} studies, {report['bootstrap_attempts']} bootstrap draws, "
          f"{report['seconds_cpu']:.1f} s CPU")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
