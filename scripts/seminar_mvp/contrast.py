"""Linear-algebra audit of the age × sex × diagnosis contrast, without outcomes."""

from collections import Counter
from decimal import Decimal

import numpy as np

from .cohorts import GROUPS, age_bin, percentile

TOLERANCES = (1e-10, 1e-8, 1e-12)
TERMS = ("intercept", "age", "female", "asd", "age:female", "age:asd", "female:asd", "age:female:asd")
QUADRATIC_TERMS = ("age2", "age2:female", "age2:asd", "age2:female:asd")


def design_row(age, group, site, site_columns, center, scale, adjustment=None):
    diagnosis, sex = group
    a, s, d = (float(age) - center) / scale, int(sex == "2"), int(diagnosis == "1")
    row = [1, a, s, d, a * s, a * d, s * d, a * s * d]
    if adjustment is not None:
        intercept, slope = adjustment
        q = a**2 - intercept - slope * a
        row.extend([q, q * s, q * d, q * s * d])
    return [*row, *(int(site == j) for j in site_columns)]


def design_and_contrast(rows, ages, center, scale, weights, reference, *, quadratic=False):
    site_columns = [site for site in weights if site != reference]
    adjustment = None
    if quadratic:
        standardized = (np.array([float(row.age) for row in rows]) - center) / scale
        linear = np.column_stack((np.ones(len(rows)), standardized))
        adjustment = np.linalg.lstsq(linear, standardized**2, rcond=None)[0]
    matrix = np.array([
        design_row(row.age, row.group, row.site, site_columns, center, scale, adjustment)
        for row in rows
    ], dtype=float)

    def difference_in_differences(age):
        result = np.zeros(matrix.shape[1])
        for site, weight in weights.items():
            for group, sign in zip(GROUPS, (-1, 1, 1, -1)):
                result += weight * sign * np.array(
                    design_row(age, group, site, site_columns, center, scale, adjustment)
                )
        return result

    contrast = difference_in_differences(ages[1]) - difference_in_differences(ages[0])
    terms = (*TERMS, *QUADRATIC_TERMS) if quadratic else TERMS
    return matrix, contrast, [*terms, *[f"site:{site}" for site in site_columns]]


def svd_diagnostics(matrix, contrast, tolerances=TOLERANCES):
    norm = np.linalg.norm(contrast)
    if not norm:
        raise ValueError("El contraste es cero.")
    left, values, right = np.linalg.svd(matrix, full_matrices=False)
    results, primary_h = [], None
    for tolerance in tolerances:
        cutoff = tolerance * values[0]
        keep = values > cutoff
        rank = int(keep.sum())
        basis = right[keep]
        coordinates = basis @ contrast
        # Projection covers the discarded right singular directions and the
        # implicit null space of a wide matrix with reduced SVD.
        residual = float(np.linalg.norm(contrast - coordinates @ basis) / norm)
        estimable = residual <= tolerance
        retained_condition = float(values[0] / values[keep][-1]) if rank else None
        result = {
            "tolerance": tolerance,
            "singular_value_cutoff": float(cutoff),
            "rank": rank,
            "relative_residual": residual,
            "estimable": bool(estimable),
            "condition": retained_condition if rank == matrix.shape[1] else "infinite",
            "retained_condition": retained_condition,
            "variance_factor": None,
            "representer_relative_residual": None,
        }
        if estimable:
            h = left[:, keep] @ (coordinates / values[keep])
            result["variance_factor"] = float(h @ h)
            result["representer_relative_residual"] = float(np.linalg.norm(matrix.T @ h - contrast) / norm)
            if tolerance == tolerances[0]:
                primary_h = h
        results.append(result)
    return results, values.tolist(), primary_h


def endpoint_support(rows, sites, endpoints):
    counts = Counter((row.site, row.group, age_bin(row.age)) for row in rows)
    records = []
    for index, age in enumerate(endpoints):
        lower = age_bin(age)
        for dx, sex in GROUPS:
            fields = dict(endpoint=f"a{index}", age=float(age), age_lower=lower,
                          age_upper_exclusive=lower + 2, diagnosis=dx, sex=sex)
            local_counts = [counts[site, (dx, sex), lower] for site in sites]
            records.append(dict(fields, scope="pooled", site="", n=sum(local_counts)))
            for site, n in zip(sites, local_counts):
                records.append(dict(fields, scope="site", site=site, n=n))
    return records


def concentration(rows, h):
    if h is None:
        return []
    squared = h**2
    total = squared.sum()
    site_totals, group_totals = Counter(), Counter()
    for row, value in zip(rows, squared):
        site_totals[row.site] += value
        group_totals[row.group] += value
    return [
        dict(scope="site", site=site, diagnosis="", sex="", share=float(value / total))
        for site, value in sorted(site_totals.items())
    ] + [
        dict(scope="group", site="", diagnosis=dx, sex=sex,
             share=float(group_totals[dx, sex] / total))
        for dx, sex in GROUPS
    ]


def audit_cohort(cohort, display_sites, *, fixed_ages=None, quadratic=False):
    rows = [row for row in cohort if not any(row.missing())]
    counts = Counter(row.site for row in rows)
    result = {
        "matrix_n": len(rows),
        "excluded_covariates": len(cohort) - len(rows),
        "site_counts": dict(sorted(counts.items())),
        "singleton_sites": sorted(site for site, n in counts.items() if n == 1),
        "status": "no_complete_covariates",
        "ages": list(map(float, fixed_ages)) if fixed_ages is not None else None,
        "age_center": None,
        "age_scale": None,
        "site_weights": {},
        "reference_site": None,
        "columns": [],
        "contrast": [],
        "singular_values": [],
        "diagnostics": [],
    }
    if not rows:
        support = endpoint_support(rows, display_sites, fixed_ages) if fixed_ages is not None else []
        return result, support, []
    ages = sorted(row.age for row in rows)
    endpoints = fixed_ages
    if endpoints is None:
        endpoints = tuple(percentile(ages, p).quantize(Decimal("0.1")) for p in (25, 75))
    values = np.array([float(age) for age in ages])
    weights = {site: counts[site] / len(rows) for site in sorted(counts)}
    center = float(values.mean())
    # A fixed contrast can still be queried after all observed ages become equal.
    # Using a unit scale keeps the parameterization defined for the rank test.
    scale = float(values.std(ddof=0))
    if scale == 0 and fixed_ages is not None and endpoints[0] != endpoints[1]:
        scale = 1.0
    reference = next(iter(weights))
    result.update(ages=list(map(float, endpoints)), age_center=center, age_scale=scale,
                  site_weights=weights, reference_site=reference)
    support = endpoint_support(rows, display_sites, endpoints)
    if endpoints[0] == endpoints[1]:
        result["status"] = "degenerate_contrast"
        return result, support, []
    matrix, contrast, columns = design_and_contrast(
        rows, endpoints, center, scale, weights, reference, quadratic=quadratic,
    )
    diagnostics, singular_values, h = svd_diagnostics(matrix, contrast)
    result.update(status="estimable" if diagnostics[0]["estimable"] else "not_estimable",
                  columns=columns, contrast=contrast.tolist(), singular_values=singular_values,
                  diagnostics=diagnostics)
    return result, support, concentration(rows, h)
