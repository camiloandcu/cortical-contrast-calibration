"""Generate the fixed-age, paired basis audit of ABIDE I."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
from tempfile import TemporaryDirectory

from build_seminar_mvp import write_csv

LABELS = {
    "complete_short": "Completa · 13,5–17,3",
    "window_short": "P20–P80 · 13,5–17,3",
    "complete_wide": "Completa · 11,6–20,0",
}
KEY = ("scenario", "removed_site", "a0", "a1")
MODEL = ("basis", "matrix_n", "site_count", "status", "stable", "rank", "columns",
         "variance", "peak_share", "peak_site")


def export(stage, comparisons):
    def record(item, fields):
        return {field: item[field] for field in fields}

    models = [row[basis] for row in comparisons for basis in ("linear", "quadratic")]
    paired = (*KEY, "matrix_n", "site_count", "empty_pooled_cells", "variance_ratio")
    write_csv(stage / "comparisons.csv", paired, [record(row, paired) for row in comparisons])
    write_csv(stage / "models.csv", (*KEY, *MODEL), [record(row, (*KEY, *MODEL)) for row in models])
    support = ("endpoint", "age", "age_lower", "age_upper_exclusive", "diagnosis", "sex",
               "n", "contributing_sites")
    write_csv(stage / "endpoint_support.csv", (*KEY, *support), [
        dict(record(row, KEY), **record(cell, support))
        for row in comparisons for cell in row["linear"]["support"]
    ])
    shares = ("scope", "site", "diagnosis", "sex", "share")
    write_csv(stage / "concentration.csv", (*KEY, "basis", *shares), [
        dict(record(row, (*KEY, "basis")), **record(share, shares))
        for row in models for share in row["concentration"]
    ])


def write_report(stage, comparisons, summary):
    from seminar_mvp.report import table

    def numeric(value):
        return "—" if value is None else f"{value:.3f}"

    baseline, deletions = [], []
    for scenario, decision in summary["decision_checks"].items():
        applicable = [row for row in comparisons if row["scenario"] == scenario]
        root, *removed = applicable
        linear, quadratic = root["linear"], root["quadratic"]
        baseline.append([
            LABELS[scenario], root["matrix_n"],
            f"{linear['rank']}/{linear['columns']}",
            f"{quadratic['rank']}/{quadratic['columns']}",
            numeric(linear["variance"]), numeric(quadratic["variance"]),
            numeric(root["variance_ratio"]), root["empty_pooled_cells"],
        ])
        largest = max((row for row in removed if row["variance_ratio"] is not None),
                      key=lambda row: row["variance_ratio"], default=None)
        deletions.append([
            LABELS[scenario], len(removed),
            sum(not (row["linear"]["stable"] and row["quadratic"]["stable"]) for row in removed),
            sum(row["empty_pooled_cells"] > 0 for row in removed),
            (f"{largest['removed_site']} · {numeric(largest['variance_ratio'])}" if largest else "—"),
            "Sí" if decision["both_bases_stable"] and decision["support_without_empty_cells"] else "No",
        ])
    main = table(("Configuración", "n", "Rango lineal", "Rango cuadrático", "Factor lineal",
                  "Factor cuadrático", "Razón cuadrático/lineal", "Celdas vacías"), baseline)
    withdrawal = table(("Configuración", "Retiradas", "Alguna base inestable",
                        "Retiradas con celdas vacías", "Mayor razón y sitio",
                        "Estabilidad y soporte en todas las corridas"), deletions)
    provenance = summary["provenance"]
    (stage / "report.html").write_text(f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ABIDE I · Sensibilidad a la forma de la edad</title>
<style>
body {{font: 16px/1.55 system-ui,sans-serif; color:#172d39; max-width:1050px;
       margin:auto; padding:24px; overflow-wrap:anywhere}}
h1,h2 {{line-height:1.2}} .scroll {{overflow-x:auto}}
table {{width:100%; min-width:690px; border-collapse:collapse; overflow-wrap:normal}}
th,td {{text-align:left; padding:.55em; border-bottom:1px solid #b7c8d3}}
tbody th,td {{white-space:nowrap}} thead {{background:#e5f0f4}}
</style></head><body>
<h1>¿Cuánto depende el contraste de la forma de la edad?</h1>
<p>Comparación de una base lineal y una cuadrática a las mismas edades, en las mismas filas.
La ventana P20–P80 se toma del segundo MVP. El contraste amplio en la cohorte completa
es el control descriptivo de escasez. En pantallas estrechas se puede desplazar cada tabla.</p>
<h2>Diseños con todos sus sitios</h2>
<div class="scroll" tabindex="0" role="region" aria-label="Diseños completos">{main}</div>
<h2>Retirar un sitio a la vez</h2>
<div class="scroll" tabindex="0" role="region" aria-label="Retiradas">{withdrawal}</div>
<h2>Alcance</h2>
<p>La razón compara los factores de varianza bajo errores independientes de varianza
unitaria, en el mismo conjunto de filas y a las mismas edades. El soporte agrupado
se mide en los bins de dos años del primer MVP. La comparación mantiene fijas las
edades al retirar cada sitio. La precisión empírica y la cobertura quedan abiertas.</p>
<p>Las tablas CSV contienen los pares, diagnósticos, recuentos y concentración.
El resumen conserva resultados por tolerancia y huellas de archivos. Derivado
bilateral de ABIDE I. SHA-256 <code>{provenance['input_sha256']}</code>.
Fecha UTC {provenance['generated_on_utc']}.</p>
</body></html>
""", encoding="utf-8")


def build(input_path, output):
    import numpy

    from seminar_mvp.age_basis import run_age_basis
    from seminar_mvp.cohorts import read_input
    from seminar_mvp.contrast import TOLERANCES

    if output.exists() or output.is_symlink():
        raise ValueError("La carpeta de salida ya existe. Indique una ruta nueva.")
    rows, input_hash = read_input(input_path)
    comparisons, decision = run_age_basis(rows)
    summary = {
        "schema_version": 1,
        "provenance": {
            "input_sha256": input_hash,
            "generated_on_utc": datetime.now(timezone.utc).date().isoformat(),
            "versions": {"Python": platform.python_version(), "NumPy": numpy.__version__},
        },
        "svd_tolerances": TOLERANCES, "decision_checks": decision, "comparisons": comparisons,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".age-basis-", dir=output.parent) as working:
        stage = Path(working) / "run"
        stage.mkdir()
        export(stage, comparisons)
        write_report(stage, comparisons, summary)
        summary["artifact_sha256"] = {path.name: hashlib.sha256(path.read_bytes()).hexdigest()
                                      for path in sorted(stage.iterdir())}
        (stage / "summary.json").write_text(
            json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + "\n", encoding="utf-8")
        stage.rename(output)


def main():
    parser = argparse.ArgumentParser(description="Auditar la sensibilidad a la base de edad en ABIDE I.")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        build(args.input, args.output)
    except ImportError as error:
        parser.exit(1, f"Dependencia no disponible ({error.name}). Consulte README.md.\n")
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(1, f"No se generó la auditoría: {error}\n")
    print(f"Auditoría generada en {args.output}")


if __name__ == "__main__":
    main()
