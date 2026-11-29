"""Run the SD3 acceptance checks using only the control seed namespace."""

from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
from importlib.metadata import version
from io import StringIO
from pathlib import Path

import numpy as np
from scipy.stats import t

from scripts.seminar_mvp.cohorts import GROUPS

from .combat import harmonize
from .design import SHORT, WIDE, build_design
from .generation import SIGNS, create_scenario, derive_seed, fit_reference, generator
from .inference import METHODS, bootstrap_intervals, bootstrap_study
from .models import REGIONS, ALPHAS, FitFailure, gls, ols, require_full_rank


def source_checksums():
    scripts = Path(__file__).resolve().parents[1]
    core = [scripts / "cortical_benchmark" / f"{name}.py" for name in
            ("combat", "controls", "design", "generation", "inference", "models")]
    shared = [scripts / "seminar_mvp" / f"{name}.py" for name in ("cohorts", "contrast")]
    return {str(path.relative_to(scripts)): sha256(path.read_bytes()).hexdigest()
            for path in (*core, *shared)}


def check(condition, label):
    if not condition:
        raise RuntimeError(f"SD3 control failed: {label}")


def ols_control(design):
    w, l, x = design.joint, design.contrast, design.x
    z = w[:, x.shape[1]:]
    rng = generator("control", "OLS", 1, 0, "outer-error")
    beta_truth = rng.normal(0, 0.25, size=(w.shape[1], REGIONS))
    perturbation = rng.normal(0, 0.08, size=(len(w), REGIONS))
    q, _ = np.linalg.qr(w)
    outcome = w @ beta_truth + perturbation - q @ (q.T @ perturbation)
    beta, _, joint = ols(w, outcome, l)
    _, _, adjusted = ols(x, outcome - z @ beta[x.shape[1]:], l[:, :x.shape[1]])
    check(np.all(np.abs(beta - beta_truth) <= 1e-8 * np.maximum(1, np.abs(beta_truth))),
          "OLS exact recovery")
    check(np.allclose(joint.point, adjusted.point, atol=1e-8, rtol=1e-8),
          "OLS additive identity")

    # Independent Frisch–Waugh–Lovell calculation using a residualized
    # biological matrix and its pseudoinverse, with the joint residual df.
    nuisance_q, _ = np.linalg.qr(z)
    residualized_x = x - nuisance_q @ (nuisance_q.T @ x)
    residualized_y = outcome - nuisance_q @ (nuisance_q.T @ outcome)
    inverse = np.linalg.pinv(residualized_x)
    partial_beta = inverse @ residualized_y
    partial_error = residualized_y - residualized_x @ partial_beta
    projected_l = l[:, :x.shape[1]]
    se = np.sqrt(np.sum((projected_l @ inverse) ** 2, axis=1)[:, None]
                 * np.sum(partial_error**2, axis=0) / (len(w) - w.shape[1]))
    critical = t.ppf(1 - np.array(ALPHAS) / 2, len(w) - w.shape[1])[:, None, None]
    center = projected_l @ partial_beta
    intervals = np.stack((center - critical * se, center + critical * se), axis=-1)
    check(np.allclose(intervals, joint.intervals(), atol=1e-10, rtol=1e-10),
          "joint OLS interval reference")
    return {
        "maximum_coefficient_error": float(np.max(np.abs(beta - beta_truth))),
        "maximum_identity_error": float(np.max(np.abs(joint.point - adjusted.point))),
        "maximum_interval_error": float(np.max(np.abs(intervals - joint.intervals()))),
    }


def audit_designs(population):
    result, matrices = {}, {}
    designs = {
        "observed": (population, (WIDE, SHORT)),
        "balanced": (population.balanced(), (WIDE,)),
        "restricted": (population.restricted(), (SHORT,)),
    }
    for name, (cohort, endpoints) in designs.items():
        for quadratic in (False, True):
            label = f"{name}_{'quadratic' if quadratic else 'linear'}"
            try:
                design = build_design(cohort, endpoints, quadratic=quadratic)
            except FitFailure as error:
                result[label] = dict(accepted=False, failure=str(error), rows=len(cohort.rows),
                                     removed_singletons=cohort.singleton_sites)
                continue
            audits = [design.audit(i) for i in range(len(endpoints))]
            matrices[label + "_E1"] = design.joint
            models = {"E1": design.columns}
            for method in ("H0", "H1"):
                matrix, columns = design.protection(method)
                matrices[f"{label}_{method}"] = matrix
                models[method] = columns
                n = len(design.weights)
                terms = ("age", "female", "asd", "age2") if quadratic else ("age", "female", "asd")
                if method == "H1":
                    terms = design.columns[1:design.x.shape[1]]
                check(columns[n:] == terms, f"{label}: {method} protection")
            restrictions = {}
            for method in models:
                try:
                    require_full_rank(matrices[f"{label}_{method}"])
                    restrictions[method] = "ok"
                except FitFailure as error:
                    restrictions[method] = str(error)
            accepted = (all(row["diagnostics"][0]["estimable"] for row in audits)
                        and all(value == "ok" for value in restrictions.values()))
            result[label] = dict(accepted=accepted, contrasts=audits, models=models,
                                 software_status=restrictions)
    hashes = {label: sha256(matrix.astype("<f8").tobytes()).hexdigest()
              for label, matrix in matrices.items()}
    return result, matrices, hashes


def generator_controls(population, outcome, compare_upstream=False):
    observed = build_design(population, (WIDE, SHORT))
    reference, fitted = fit_reference(observed, outcome)
    scaled_residuals = (outcome - fitted.mean) / reference.relative_scale[observed.sites]
    scenarios = {
        name: create_scenario(name, "control", observed, population, reference, scaled_residuals)
        for name in ("A01", "A02", "A03", "A04", "A06", "B01", "C01", "C02", "D01", "D02")
    }
    for name, scenario in scenarios.items():
        expected = 0 if int(name[1:]) % 2 else 0.15 * SIGNS * reference.sigma
        check(np.allclose(scenario.truth()[0], expected * (3.8 / 8.4 if name[0] == "D" else 1),
                          atol=1e-12, rtol=1e-12), f"{name}: declared structural truth")
    check(np.all(scenarios["B01"].delta == 1), "additive site control")
    balanced = scenarios["A06"].design.population
    balance = Counter((row.site, row.age, row.group) for row in balanced.rows)
    keys = {(site, age) for site, age, _ in balance}
    check(all(len({balance[site, age, group] for group in GROUPS}) == 1
              for site, age in keys), "balanced site ages")
    parent = scenarios["A04"]
    subset = scenarios["D02"]
    check(np.array_equal(subset.draw(1), parent.draw(1)[subset.design_indices]), "A–D pairing")
    check(np.array_equal(parent.draw(1), parent.draw(1)), "external deterministic realization")
    seeds = {derive_seed(phase, name, rep, inner, "bootstrap-error")
             for phase in ("control", "pilot", "evaluation")
             for name in ("A01", "A02", "A03", "A04")
             for rep in range(1, 31) for inner in range(1, 1000)}
    check(len(seeds) == 3 * 4 * 30 * 999, "bootstrap stream partition")

    fixture = parent.draw(1)
    boot = bootstrap_study(parent.design, fixture, "control", parent.name, 1, 10)
    repeat = bootstrap_study(parent.design, fixture, "control", parent.name, 1, 3)
    check(np.array_equal(boot.points[:3], repeat.points, equal_nan=True), "nested bootstrap prefix")
    check(np.isfinite(boot.points).all(), "control bootstrap fits")
    basic, corrected, valid = bootstrap_intervals(boot.observed.point, boot.points, boot.plugin_truth)
    check(np.isfinite(basic).all() and np.isfinite(corrected).all(), "control interval computation")
    failed = gls(observed.joint, fixture, observed.contrast, observed.sites, max_iterations=0)
    check(np.all(failed.status == "max_iterations") and np.isnan(failed.estimate.point).all(),
          "GLS convergence failure is explicit")
    result = dict(reference_successful_regions=int(np.sum(fitted.status == "ok")),
                  reference_iterations=int(fitted.iterations.max()),
                  reference_scale_bound_alerts=int(np.sum(fitted.active_bounds)),
                  reference_factor_sha256=sha256(reference.factor.astype("<f8").tobytes()).hexdigest(),
                  bootstrap_control_attempts=len(boot.points),
                  bootstrap_minimum_valid=int(valid.min()),
                  bootstrap_method_failures=dict(zip(METHODS, boot.failures)),
                  seeds_checked=len(seeds),
                  truth_family="A/B/C/D control only",
                  control_replicates_use_reserved=False)
    if compare_upstream:
        quadratic = create_scenario("C02", "control", observed, population, reference,
                                    scaled_residuals, quadratic=True)
        result["upstream_comparison"] = compare_combat((scenarios["A01"], parent, quadratic))
    parameters = dict(reference_median=reference.midpoint, reference_factor=reference.factor,
                      reference_sigma=reference.sigma, relative_site_scale=reference.relative_scale)
    return result, parameters


def compare_combat(scenarios):
    import pandas as pd
    from neuroCombat import neuroCombat

    errors = {}
    for scenario in scenarios:
        outcome = scenario.draw(1)
        design = scenario.design
        n = len(design.weights)
        for method in ("H0", "H1"):
            matrix, columns = design.protection(method)
            covariates = pd.DataFrame(matrix[:, n:], columns=columns[n:])
            covariates["batch"] = design.sites
            with redirect_stdout(StringIO()):
                reference = neuroCombat(outcome.T, covariates, "batch", continuous_cols=columns[n:])
            check(np.array_equal(reference["info"]["design"], matrix.astype("float32")),
                  f"{scenario.name}/{method}: upstream protection")
            adjusted = harmonize(outcome, matrix, design.sites)
            error = float(np.max(np.abs(adjusted - reference["data"].T)))
            check(error <= 2e-5, f"{scenario.name}/{method}: upstream ComBat agreement")
            errors[f"{scenario.name}_{method}"] = error
    return dict(neuroCombat=version("neuroCombat"), pandas=version("pandas"),
                maximum_absolute_differences=errors, tolerance=2e-5)


def run_controls(population, outcome, *, compare_upstream=False):
    designs, matrices, hashes = audit_designs(population)
    accepted = all(design["accepted"] for design in designs.values())
    result = dict(accepted=accepted, designs=designs, matrix_sha256=hashes)
    if not accepted:
        return result, matrices, {}
    result["ols"] = ols_control(build_design(population, (WIDE, SHORT)))
    result["generator"], parameters = generator_controls(population, outcome, compare_upstream)
    return result, matrices, parameters
