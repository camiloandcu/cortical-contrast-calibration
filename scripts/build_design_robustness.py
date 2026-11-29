"""Build the local ABIDE I site-deletion and age-window audit."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
from tempfile import TemporaryDirectory

from build_seminar_mvp import write_csv


METRICS = (
    "n", "matrix_n", "excluded_covariates", "site_count", "status", "rank", "columns",
    "estimable_at_all_tolerances", "variance_factor", "max_site_share", "max_share_site",
    "min_pooled_n", "min_contributing_sites", "empty_pooled_cells",
)


def write_results(output, designs, deletions, support):
    def metrics(row):
        a0, a1 = row["ages"] or (None, None)
        return dict(design=row["design"], a0=a0, a1=a1, **{key: row[key] for key in METRICS})

    fieldnames = ("design", "a0", "a1", *METRICS)
    write_csv(output / "designs.csv", (*fieldnames, "window_lower", "window_upper",
                                       "bounds_inclusion", "duplicate_of"), [
        dict(metrics(row), window_lower=row["bounds"][0], window_upper=row["bounds"][1],
             bounds_inclusion=row["bounds_inclusion"], duplicate_of=row["duplicate_of"])
        for row in designs
    ])
    write_csv(output / "site_deletions.csv", (*fieldnames, "removed_site", "variance_ratio",
                                                "newly_empty_pooled_cells"), [
        dict(metrics(row), removed_site=row["removed_site"], variance_ratio=row["variance_ratio"],
             newly_empty_pooled_cells=row["newly_empty_pooled_cells"])
        for row in deletions
    ])
    support_fields = ("design", "removed_site", "endpoint", "age", "age_lower", "age_upper_exclusive",
                      "diagnosis", "sex", "n", "contributing_sites")
    write_csv(output / "endpoint_support.csv", support_fields,
              [{key: row[key] for key in support_fields} for row in support])


def build(input_path, output):
    import matplotlib
    matplotlib.use("Agg")
    import numpy

    from seminar_mvp.cohorts import read_input
    from seminar_mvp.contrast import TOLERANCES
    from seminar_mvp.robustness import MIN_AGE_SPAN, WINDOWS, run_robustness
    from seminar_mvp.robustness_report import draw_site_map, write_sheet

    if output.exists() or output.is_symlink():
        raise ValueError("La carpeta de salida ya existe. Indique una ruta nueva.")
    rows, input_hash = read_input(input_path)
    designs, deletions, support, chosen = run_robustness(rows)
    summary = {
        "schema_version": 1,
        "provenance": {
            "input_name": input_path.name, "input_sha256": input_hash,
            "generated_on_utc": datetime.now(timezone.utc).date().isoformat(),
            "versions": {"Python": platform.python_version(), "NumPy": numpy.__version__,
                         "Matplotlib": matplotlib.__version__},
        },
        "configuration": {
            "new_window_percentiles": WINDOWS,
            "age_bin_width_years": 2,
            "minimum_age_span_years_for_discussion": int(MIN_AGE_SPAN),
            "svd_tolerances": TOLERANCES,
            "site_deletion_keeps_target_ages": True,
        },
        "designs": designs,
        "site_deletions": deletions,
        "windows_for_discussion": chosen,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".design-robustness-", dir=output.parent) as working:
        stage = Path(working) / "run"
        stage.mkdir()
        write_results(stage, designs, deletions, support)
        with matplotlib.rc_context({"svg.hashsalt": "abide1-design-robustness",
                                    "font.family": "DejaVu Sans"}):
            draw_site_map(stage, designs, deletions)
        write_sheet(stage, summary, deletions)
        summary["artifact_sha256"] = {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                                      for path in sorted(stage.iterdir())}
        (stage / "summary.json").write_text(
            json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
        stage.rename(output)


def main():
    parser = argparse.ArgumentParser(description="Auditar robustez descriptiva por edad y sitio en ABIDE I.")
    parser.add_argument("--input", type=Path, required=True, help="Derivado bilateral local")
    parser.add_argument("--output", type=Path, required=True, help="Ruta nueva para publicar la ejecución")
    args = parser.parse_args()
    try:
        build(args.input, args.output)
    except ImportError as error:
        parser.exit(1, f"Dependencia no disponible ({error.name}). Consulte el entorno en README.md.\n")
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(1, f"No se generó la auditoría: {error}\n")
    print(f"Auditoría generada en {args.output}")


if __name__ == "__main__":
    main()
