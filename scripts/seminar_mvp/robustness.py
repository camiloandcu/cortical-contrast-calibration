"""Fixed-target site deletions and prespecified age windows."""

from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from math import isclose

from .cohorts import AGE_STEP, define_cohorts, percentile, verify_flow
from .contrast import audit_cohort

BASELINE = "complete"
WINDOWS = ((15, 85), (20, 80), (25, 75))
MIN_AGE_SPAN = Decimal(4)


def window_bound(age, rounding):
    return int((age / AGE_STEP).to_integral_value(rounding=rounding)) * AGE_STEP


def define_designs(rows):
    cohorts, flow, original_bounds = define_cohorts(rows)
    verify_flow(flow)
    complete = cohorts[BASELINE]
    pooled_ages = sorted(row.age for row in complete if row.age is not None)
    designs = [
        (BASELINE, complete, None, (None, None), "unrestricted"),
        ("p10_p90", cohorts["age_window"], (10, 90), original_bounds or (None, None), "inclusive"),
    ]
    for lower, upper in WINDOWS:
        bounds = (None, None)
        selected = []
        if pooled_ages:
            left = window_bound(percentile(pooled_ages, lower), ROUND_CEILING)
            right = window_bound(percentile(pooled_ages, upper), ROUND_FLOOR)
            bounds = (left, right)
            selected = [row for row in complete if row.age is not None and left <= row.age < right]
        designs.append((f"p{lower}_p{upper}", selected, (lower, upper), bounds, "right_exclusive"))
    return designs


def run_design(rows, sites, *, fixed_ages=None):
    audit, support, shares = audit_cohort(rows, sites, fixed_ages=fixed_ages)
    pooled = [record for record in support if record["scope"] == "pooled"]
    by_cell = {(record["endpoint"], record["diagnosis"], record["sex"]): 0 for record in pooled}
    for record in support:
        if record["scope"] == "site" and record["n"]:
            by_cell[record["endpoint"], record["diagnosis"], record["sex"]] += 1
    stable = bool(audit["diagnostics"]) and all(row["estimable"] for row in audit["diagnostics"])
    primary = audit["diagnostics"][0] if audit["diagnostics"] else {}
    maximum = max((share for share in shares if share["scope"] == "site"),
                  key=lambda share: share["share"], default={})
    overview = {
        "n": len(rows), "matrix_n": audit["matrix_n"], "excluded_covariates": audit["excluded_covariates"],
        "site_count": len(audit["site_counts"]), "status": audit["status"],
        "ages": audit["ages"], "estimable_at_all_tolerances": stable,
        "rank": primary.get("rank"), "columns": len(audit["columns"]),
        "tolerance_results": audit["diagnostics"],
        "variance_factor": primary.get("variance_factor"),
        "max_site_share": maximum.get("share"), "max_share_site": maximum.get("site"),
        "min_pooled_n": min((record["n"] for record in pooled), default=None),
        "min_contributing_sites": min(by_cell.values(), default=None),
        "empty_pooled_cells": sum(record["n"] == 0 for record in pooled) if pooled else None,
    }
    for record in pooled:
        record["contributing_sites"] = by_cell[record["endpoint"], record["diagnosis"], record["sex"]]
    return overview, pooled, audit["site_counts"]


def empty_cells(support):
    return {(row["endpoint"], row["diagnosis"], row["sex"]) for row in support if row["n"] == 0}


def run_robustness(rows):
    sites = sorted({row.site for row in rows if row.site})
    overviews, deletions, supports, preceding = [], [], [], []
    for name, cohort, percentiles, bounds, inclusion in define_designs(rows):
        original, support, matrix_sites = run_design(cohort, sites)
        duplicate = next((old_name for old_name, old_cohort in preceding if cohort == old_cohort), None)
        preceding.append((name, cohort))
        original.update(design=name, percentiles=percentiles, bounds=[str(x) if x is not None else None
                        for x in bounds], bounds_inclusion=inclusion, duplicate_of=duplicate)
        overviews.append(original)
        supports.extend(dict(design=name, removed_site="", **record) for record in support)
        empty_before = empty_cells(support)
        if original["ages"] is None:
            continue
        fixed = tuple(Decimal(str(age)) for age in original["ages"])
        for removed in matrix_sites:
            remaining = [row for row in cohort if row.site != removed]
            result, support, _ = run_design(remaining, sites, fixed_ages=fixed)
            factor, reference = result["variance_factor"], original["variance_factor"]
            ratio = factor / reference if factor is not None and reference else None
            if ratio is not None and ratio < 1 and not isclose(ratio, 1, abs_tol=1e-8):
                raise ValueError("El factor de varianza bajó al quitar filas del mismo contraste.")
            deletions.append(dict(design=name, removed_site=removed, variance_ratio=ratio,
                                  newly_empty_pooled_cells=len(empty_cells(support) - empty_before), **result))
            supports.extend(dict(design=name, removed_site=removed, **record) for record in support)

    return overviews, deletions, supports, choose_windows(overviews, deletions)


def choose_windows(overviews, deletions):
    baseline = overviews[0]
    chosen = []
    for window in overviews[1:]:
        local = [row for row in deletions if row["design"] == window["design"]]
        age_span = (Decimal(str(window["ages"][1])) - Decimal(str(window["ages"][0]))
                    if window["ages"] else None)
        checks = {
            "age_span": age_span is not None and age_span >= MIN_AGE_SPAN,
            "more_contributing_sites": baseline["min_contributing_sites"] is not None
            and window["min_contributing_sites"] is not None
            and window["min_contributing_sites"] > baseline["min_contributing_sites"],
            "pooled_count_preserved": baseline["min_pooled_n"] is not None
            and window["min_pooled_n"] is not None and window["min_pooled_n"] >= baseline["min_pooled_n"],
            "site_share_not_higher": baseline["max_site_share"] is not None
            and window["max_site_share"] is not None
            and (window["max_site_share"] <= baseline["max_site_share"]
                 or isclose(window["max_site_share"], baseline["max_site_share"], abs_tol=1e-12)),
            "estimability_stable": window["estimable_at_all_tolerances"] and bool(local)
            and all(row["estimable_at_all_tolerances"] for row in local),
            "pooled_support_after_site_deletion": bool(local) and all(row["empty_pooled_cells"] == 0 for row in local),
        }
        window["decision_checks"] = checks
        if all(checks.values()):
            chosen.append((age_span, window["max_site_share"], window["design"]))
    if not chosen:
        return []
    largest = max(span for span, _, _ in chosen)
    lowest_share = min(share for span, share, _ in chosen if span == largest)
    return [name for span, share, name in chosen
            if span == largest and isclose(share, lowest_share, rel_tol=0, abs_tol=1e-12)]
