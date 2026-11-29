"""Build the local, aggregate-only ABIDE I design audit."""

import argparse
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
from tempfile import TemporaryDirectory


def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def build(input_path, output):
    import matplotlib
    import numpy

    from seminar_mvp.cohorts import AGE_STEP, aggregate, define_cohorts, read_input, verify_flow
    from seminar_mvp.contrast import TOLERANCES, audit_cohort
    from seminar_mvp.figures import write_figures
    from seminar_mvp.report import verify_contrast_outputs, write_report

    if output.exists() or output.is_symlink():
        raise ValueError("La carpeta de salida ya existe. Indique una ruta nueva.")
    rows, input_hash = read_input(input_path)
    cohorts, flow, bounds = define_cohorts(rows)
    verify_flow(flow)
    sites_table, age_table, summaries, bins = aggregate(cohorts)
    sites = sorted({row.site for row in rows if row.site})
    audits, diagnostics, support, shares = {}, [], [], []
    for name, cohort in cohorts.items():
        if name == "bilateral":
            continue
        audit, endpoints, concentration = audit_cohort(cohort, sites)
        audits[name] = audit
        if audit["excluded_covariates"] != summaries[name]["n_with_incomplete_covariates"]:
            raise ValueError(f"La matriz de {name} no reconcilia sus exclusiones.")
        diagnostics.extend(dict(cohort=name, **row) for row in audit["diagnostics"])
        support.extend(dict(cohort=name, **row) for row in endpoints)
        shares.extend(dict(cohort=name, **row) for row in concentration)
    verify_contrast_outputs(audits, support, shares)
    summary = {
        "schema_version": 1,
        "provenance": {
            "input_name": input_path.name,
            "input_sha256": input_hash,
            "generated_on_utc": datetime.now(timezone.utc).date().isoformat(),
            "versions": {"Python": platform.python_version(), "NumPy": numpy.__version__,
                         "Matplotlib": matplotlib.__version__},
        },
        "configuration": {
            "age_bin_width_years": AGE_STEP,
            "age_bin_left_edges": bins,
            "age_window_percentiles": [10, 90],
            "age_window_inclusive": [str(age) for age in bounds] if bounds else None,
            "contrast_age_percentiles": [25, 75],
            "contrast_age_rounding": "0.1 years, ties to even",
            "percentile_interpolation": "linear, (n - 1) * p",
            "age_scaling": "mean and population standard deviation",
            "svd_tolerances": TOLERANCES,
            "anatomical_sensitivity": "both raw anatomy raters equal OK",
            "matrix_covariates": ["age", "site", "diagnosis", "sex"],
        },
        "checks": {
            "unique_subject_and_file_ids": True,
            "integrity_flags_consistent": True,
            "flow_reconciled": True,
            "site_and_age_denominators_reconciled": True,
            "matrix_exclusions_reconciled": True,
            "endpoint_support_reconciled": True,
            "concentration_normalized_where_estimable": True,
        },
        "cohorts": summaries,
        "flow": flow,
        "contrast": audits,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".seminar-mvp-", dir=output.parent) as working:
        stage = Path(working) / "run"
        stage.mkdir()
        flow_rows = [dict(cohort=name, disposition=kind, n=n) for name, entry in flow.items()
                     for kind, n in entry.items()]
        group_fields = ("cohort", "site", "diagnosis", "sex")
        tables = (
            ("flow", ("cohort", "disposition", "n"), flow_rows),
            ("site_groups", (*group_fields, "n"), sites_table),
            ("age_bins", (*group_fields, "age_lower", "age_upper_exclusive", "n"), age_table),
            ("configurations", ("cohort", "n", "n_with_incomplete_covariates", "age_missing",
                                "site_missing", "diagnosis_missing", "sex_missing"), [
                dict(cohort=name, n=entry["n"],
                     n_with_incomplete_covariates=entry["n_with_incomplete_covariates"],
                     **{f"{key}_missing": n for key, n in entry["missing_covariates"].items()})
                for name, entry in summaries.items()
            ]),
            ("contrast_diagnostics", ("cohort", "tolerance", "singular_value_cutoff", "rank",
                                      "relative_residual", "estimable", "condition", "retained_condition",
                                      "variance_factor", "representer_relative_residual"), diagnostics),
            ("endpoint_support", (*group_fields, "endpoint", "age", "age_lower", "age_upper_exclusive",
                                  "scope", "n"), support),
            ("contrast_concentration", (*group_fields, "scope", "share"), shares),
        )
        for filename, fields, records in tables:
            write_csv(stage / f"{filename}.csv", fields, records)
        write_figures(flow, sites_table, age_table, bins, stage)
        write_report(stage, summary, support, shares, sites_table)
        summary["artifact_sha256"] = {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                                      for path in sorted(stage.iterdir())}
        (stage / "summary.json").write_text(
            json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
        stage.rename(output)


def main():
    parser = argparse.ArgumentParser(description="Generar la auditoría descriptiva del diseño de ABIDE I.")
    parser.add_argument("--input", type=Path, required=True, help="Derivado bilateral local")
    parser.add_argument("--output", type=Path, required=True, help="Ruta nueva para publicar la ejecución")
    args = parser.parse_args()
    try:
        build(args.input, args.output)
    except ImportError as error:
        parser.exit(1, f"Dependencia no disponible ({error.name}). Consulte la instalación en README.md.\n")
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(1, f"No se generó la auditoría: {error}\n")
    print(f"Auditoría generada en {args.output}")


if __name__ == "__main__":
    main()
