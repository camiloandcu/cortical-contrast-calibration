"""Paired audit of the linear and quadratic age bases at fixed ages."""

from collections import Counter
from decimal import Decimal
from math import isclose

from .contrast import audit_cohort
from .robustness import define_designs

PAIRS = (
    ("complete_short", "complete", (Decimal("13.5"), Decimal("17.3"))),
    ("window_short", "p20_p80", (Decimal("13.5"), Decimal("17.3"))),
    ("complete_wide", "complete", (Decimal("11.6"), Decimal("20.0"))),
)


def stable(diagnostics):
    return bool(diagnostics) and all(item["estimable"] for item in diagnostics)


def compare_bases(rows, sites, ages, scenario, removed_site):
    key = dict(scenario=scenario, removed_site=removed_site, a0=float(ages[0]), a1=float(ages[1]))
    models = []
    for basis in ("linear", "quadratic"):
        audit, support, shares = audit_cohort(rows, sites, fixed_ages=ages, quadratic=basis == "quadratic")
        diagnostics = audit["diagnostics"]
        def cell(record):
            return record["endpoint"], record["diagnosis"], record["sex"]

        counts = Counter(cell(row) for row in support if row["scope"] == "site" and row["n"])
        pooled = [dict(row, contributing_sites=counts[cell(row)]) for row in support
                  if row["scope"] == "pooled"]
        peak = max((row for row in shares if row["scope"] == "site"),
                   key=lambda row: row["share"], default={})
        models.append({
            **key, "basis": basis, "matrix_n": audit["matrix_n"], "site_count": len(audit["site_counts"]),
            "status": audit["status"], "stable": stable(diagnostics),
            "rank": diagnostics[0]["rank"] if diagnostics else None, "columns": len(audit["columns"]),
            "diagnostics": diagnostics, "variance": diagnostics[0]["variance_factor"] if diagnostics else None,
            "peak_share": peak.get("share"), "peak_site": peak.get("site"),
            "support": pooled, "concentration": shares,
        })
    linear, quadratic = models
    for field in ("matrix_n", "site_count", "support"):
        if linear[field] != quadratic[field]:
            raise ValueError("La comparación de bases debe mantener población, edades y soporte.")
    v_linear, v_quadratic = linear["variance"], quadratic["variance"]
    ratio = v_quadratic / v_linear if v_linear and v_quadratic is not None else None
    if ratio is not None and ratio < 1 and not isclose(ratio, 1, abs_tol=1e-8):
        raise ValueError("El factor de varianza cayó al ampliar el mismo diseño con términos cuadráticos.")
    return {
        **key, "matrix_n": linear["matrix_n"], "site_count": linear["site_count"],
        "empty_pooled_cells": sum(row["n"] == 0 for row in linear["support"]),
        "variance_ratio": ratio, "linear": linear, "quadratic": quadratic,
    }


def run_age_basis(rows):
    groups = {name: members for name, members, _, _, _ in define_designs(rows)}
    comparisons = []
    for scenario, population, ages in PAIRS:
        members = [row for row in groups[population] if not any(row.missing())]
        sites = sorted({row.site for row in members})
        comparisons.append(compare_bases(members, sites, ages, scenario, ""))
        for removed in sites:
            remaining = [row for row in members if row.site != removed]
            comparisons.append(compare_bases(remaining, sites, ages, scenario, removed))
    decision = {}
    for scenario, _, _ in PAIRS:
        related = [row for row in comparisons if row["scenario"] == scenario]
        decision[scenario] = {
            "both_bases_stable": all(row["linear"]["stable"] and row["quadratic"]["stable"] for row in related),
            "support_without_empty_cells": all(row["empty_pooled_cells"] == 0 for row in related),
            "site_deletions": len(related) - 1,
        }
    return comparisons, decision
