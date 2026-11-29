"""Decision sheet and site-deletion map for the robustness audit."""

from collections import Counter
from html import escape

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Patch, Rectangle

from .figures import save
from .report import STATUS, figure, table

NAMES = {
    "complete": "Cohorte completa",
    "p10_p90": "P10–P90",
    "p15_p85": "P15–P85",
    "p20_p80": "P20–P80",
    "p25_p75": "P25–P75",
}

CRITERIA = {
    "age_span": "Comparar edades separadas al menos cuatro años",
    "more_contributing_sites": "Aumentar el mínimo de sitios por celda",
    "pooled_count_preserved": "Conservar el mínimo de personas por celda",
    "site_share_not_higher": "Mantener o reducir la concentración máxima por sitio",
    "estimability_stable": "Conservar estimabilidad en las tres tolerancias tras cada retirada",
    "pooled_support_after_site_deletion": "Conservar observaciones en cada celda tras cada retirada",
}


def draw_site_map(output, designs, deletions):
    sites = sorted({row["removed_site"] for row in deletions})
    fig, axis = plt.subplots(figsize=(max(8, .55 * len(sites) + 2), 5.2), layout="constrained")
    axis.set_title("Retirar un sitio y mantener las edades de cada contraste", loc="left", pad=18)
    if not sites:
        axis.text(.5, .5, "Sin sitios para retirar", ha="center", transform=axis.transAxes)
        axis.set_axis_off()
        save(fig, output, "site_fragility")
        return
    lookup = {(row["design"], row["removed_site"]): row for row in deletions}
    values = np.full((len(designs), len(sites)), np.nan)
    for index, design in enumerate(designs):
        for column, site in enumerate(sites):
            result = lookup.get((design["design"], site))
            if result and result["variance_ratio"] is not None:
                values[index, column] = result["variance_ratio"]
    finite = values[np.isfinite(values)]
    maximum = max(1.2, float(finite.max())) if finite.size else 1.2
    palette = plt.get_cmap("Blues").copy()
    palette.set_bad("#ece9e2")
    image = axis.imshow(values, aspect="auto", cmap=palette, vmin=1, vmax=maximum)
    for index, design in enumerate(designs):
        for column, site in enumerate(sites):
            result = lookup.get((design["design"], site))
            if result is None:
                continue
            if not result["estimable_at_all_tolerances"]:
                axis.text(column, index, "×", ha="center", va="center",
                          color="white" if values[index, column] > (maximum + 1) * .5 else "#111111")
            if result["newly_empty_pooled_cells"]:
                axis.add_patch(Rectangle((column - .46, index - .43), .92, .86, fill=False,
                                         edgecolor="#bb371f", linewidth=1.7))
    axis.set_xticks(range(len(sites)), sites, rotation=55, ha="right", fontsize=8)
    axis.set_yticks(range(len(designs)), [NAMES[row["design"]] for row in designs])
    axis.set_xlabel("Sitio retirado")
    bar = fig.colorbar(image, ax=axis, shrink=.8)
    bar.set_label("Factor de varianza relativo al diseño sin retirar sitios")
    axis.legend(handles=[
        Patch(facecolor="#ece9e2", label="Sin factor disponible o sitio ausente"),
        Patch(facecolor="none", edgecolor="#bb371f", label="Una o más celdas pierden todo su soporte"),
        Patch(facecolor="none", edgecolor="none", label="×  Estimabilidad inestable o no disponible"),
    ], loc="lower left", bbox_to_anchor=(0, 1.005), ncols=3, frameon=False, fontsize=8)
    save(fig, output, "site_fragility")


def fmt(value, *, percentage=False):
    if value is None:
        return "—"
    return f"{value:.1%}" if percentage else f"{value:.2f}" if isinstance(value, float) else value


def write_sheet(output, summary, deletions):
    designs = summary["designs"]
    chosen = summary["windows_for_discussion"]
    if chosen:
        decision = "Llevar a discusión " + ", ".join(NAMES[name] for name in chosen) + "."
    else:
        decision = ("Las ventanas evaluadas no reúnen todos los criterios de la ficha. "
                    "Conservar la cohorte completa como referencia descriptiva de escasez.")
    headline = []
    det = []
    for row in designs:
        ages = row["ages"] or (None, None)
        checks = row.get("decision_checks", {})
        failed = [CRITERIA[key] for key, passed in checks.items() if not passed]
        local = [item for item in deletions if item["design"] == row["design"]]
        losses = Counter()
        for item in local:
            if not item["estimable_at_all_tolerances"]:
                losses["estimability"] += 1
            if item["newly_empty_pooled_cells"]:
                losses["support"] += 1
        ratio = max((item for item in local if item["variance_ratio"] is not None),
                    key=lambda item: item["variance_ratio"], default=None)
        span = "–".join(fmt(age) for age in ages)
        bounds = row["bounds"]
        closing = "]" if row["bounds_inclusion"] == "inclusive" else ")"
        interval = f"[{bounds[0]}, {bounds[1]}{closing}" if all(x is not None for x in bounds) else "—"
        duplicate = NAMES[row["duplicate_of"]] if row["duplicate_of"] else "—"
        headline.append((NAMES[row["design"]], interval, span, row["n"], row["matrix_n"],
                         row["excluded_covariates"], fmt(row["min_pooled_n"]),
                         fmt(row["min_contributing_sites"]), fmt(row["max_site_share"], percentage=True),
                         row["max_share_site"] or "—", fmt(row["empty_pooled_cells"]), STATUS[row["status"]], duplicate))
        det.append((NAMES[row["design"]], len(local), losses["estimability"], losses["support"],
                    f"{fmt(ratio['variance_ratio'])} × · {ratio['removed_site']}" if ratio else "—",
                    " · ".join(failed) or ("Cumple" if checks else "Referencia")))
    panels = (
        ("Ventanas y soporte",
         table(("Configuración", "Intervalo", "a0–a1 (años)", "n", "n matriz", "Excluidas de matriz",
                "Mínimo n por celda", "Mínimo sitios por celda", "Concentración máxima", "Sitio",
                "Celdas inicialmente vacías", "Estado principal", "Misma población que"), headline)),
        ("Consecuencias de retirar sitios",
         table(("Configuración", "Retiradas", "Estimabilidad inestable o ausente", "Retiradas que vacían celdas",
                "Mayor razón de varianza", "Criterios pendientes"), det)),
    )
    sections = "".join(f'<h2>{name}</h2><div class="scroll" tabindex="0" role="region" '
                       f'aria-label="{name}">{content}</div>' for name, content in panels)
    map_html = figure(
        output, "site_fragility", "Mapa de razón de varianza y vacíos al retirar cada sitio.",
        "Los recuadros señalan la pérdida de observaciones en al menos una celda agrupada. "
        "La tabla y los CSV contienen los recuentos y razones.", 900,
    )
    digest = summary["provenance"]["input_sha256"]
    generated = summary["provenance"]["generated_on_utc"]
    (output / "report.html").write_text(f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ABIDE I · Robustez por edad y sitio</title>
<style>
body {{font: 16px/1.5 system-ui,sans-serif; max-width: 1150px; margin: auto;
       padding: 1.5rem; color: #172d39; overflow-wrap: anywhere}}
h1,h2 {{line-height: 1.15}}
.scroll {{overflow-x: auto}}
table {{border-collapse: collapse; width: 100%; min-width: 780px; font-size: .9rem;
        overflow-wrap: normal}}
td:not(:last-child), tbody th {{white-space: nowrap}}
th,td {{border-bottom: 1px solid #afc3d0; padding: .55em; text-align:left; vertical-align: top}}
thead {{background: #e5f0f4}}
figure {{margin: 1.5rem 0}} img {{width:100%; height:auto}}
figcaption {{font-size:.92rem}}
.decision {{background:#e5f0f4; padding:1rem}}
</style></head><body>
<h1>¿Qué comparación de edades resiste retirar un centro?</h1>
<p class="decision"><strong>{escape(decision)}</strong></p>
<p>Auditoría descriptiva de ABIDE I. Cada ventana tiene sus propias edades de contraste
y población. Al retirar un sitio de una ventana, se mantienen fijas esas dos edades.</p>
<p>En pantallas estrechas, desplazar las tablas y el mapa hacia los lados.</p>
{sections}
{map_html}
<h2>Cómo leer la ficha</h2>
<p>Cada celda corresponde a uno de cuatro grupos y a uno de los dos bins de pertenencia
de las edades del contraste. Los mínimos resumen las ocho celdas agrupadas.
La columna de celdas inicialmente vacías registra los vacíos que ya estaban presentes.
Las figuras y tablas computan soporte con las filas de la matriz, que cuentan con
las cuatro covariables observadas.</p>
<p>La razón de varianza compara matrices del mismo contraste, bajo errores independientes
de varianza unitaria. La participación cuadrática por sitio y el rango describen
el diseño bajo el modelo lineal compartido. La precisión empírica y la calibración
de intervalos siguen abiertas.</p>
<p>Los CSV <code>designs.csv</code>, <code>site_deletions.csv</code> y
<code>endpoint_support.csv</code> contienen los agregados. El archivo
<code>summary.json</code> conserva criterios, entorno y huellas.</p>
<p>Derivado bilateral de ABIDE I. SHA-256 <code>{digest}</code>. Fecha UTC {generated}.</p>
</body></html>
""", encoding="utf-8")
