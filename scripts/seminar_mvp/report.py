"""Standalone HTML report built from the same aggregates as the CSV files."""

from base64 import b64encode
from collections import Counter
from html import escape
from math import isclose

from .cohorts import GROUP_LABELS, GROUPS
from .figures import LABELS

STATUS = {
    "estimable": "Estimable",
    "not_estimable": "No estimable",
    "degenerate_contrast": "Contraste degenerado",
    "no_complete_covariates": "Sin covariables completas",
}
MISSING = {
    "age": "edad", "site": "sitio", "diagnosis": "diagnóstico", "sex": "sexo",
}
FLOW = {
    "regions_incomplete_only": "solo regiones incompletas",
    "values_invalid_only": "solo medidas inválidas",
    "regions_incomplete_and_values_invalid": "regiones incompletas y medidas inválidas",
    "age_missing": "edad faltante",
    "outside_window": "fuera de la ventana",
    "anatomy_missing": "evaluación anatómica faltante",
    "anatomy_non_ok": "evaluación anatómica distinta de OK",
}


def table(headers, rows):
    header = "".join(f'<th scope="col">{escape(str(cell))}</th>' for cell in headers)
    body = ""
    for row in rows:
        first, *rest = row
        cells = "".join(f"<td>{escape(str(cell))}</td>" for cell in rest)
        body += f'<tr><th scope="row">{escape(str(first))}</th>{cells}</tr>'
    return f"<table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table>"


def figure(output, name, alt, caption, min_width=0):
    encoded = b64encode((output / f"{name}.svg").read_bytes()).decode("ascii")
    img = f'<img src="data:image/svg+xml;base64,{encoded}" alt="{escape(alt, quote=True)}">'
    if min_width:
        img = (f'<div class="scroll" tabindex="0" role="region" aria-label="{escape(alt, quote=True)}">'
               f'<div style="min-width:{min_width}px">{img}</div></div>')
    return f"<figure>{img}<figcaption>{escape(caption)}</figcaption></figure>"


def show(value):
    if value is None:
        return "—"
    if value == "infinite":
        return "∞"
    return f"{value:.4g}" if isinstance(value, float) else value


def write_report(output, summary, support, shares, site_counts):
    counts = Counter()
    for row in site_counts:
        counts[row["cohort"], row["diagnosis"], row["sex"]] += row["n"]
    flow_rows = []
    matrix_rows = []
    sensitivity = []
    for name, section in summary["cohorts"].items():
        exclusion = ", ".join(f"{FLOW[key]} ({n})" for key, n in summary["flow"][name].items()
                              if key != "included")
        missing = ", ".join(f"{label}: {section['missing_covariates'][key]}" for key, label in MISSING.items())
        flow_rows.append([LABELS[name], section["n"], *[counts[(name, *group)] for group in GROUPS],
                          section["n"] - sum(counts[(name, *group)] for group in GROUPS),
                          missing, exclusion or "Entrada"])
        if name == "bilateral":
            continue
        audit = summary["contrast"][name]
        ages = audit["ages"] or (None, None)
        primary = next(iter(audit["diagnostics"]), {})
        max_site = max((row for row in shares if row["cohort"] == name and row["scope"] == "site"),
                       key=lambda row: row["share"], default=None)
        concentration = f"{max_site['site']} ({max_site['share']:.1%})" if max_site else "—"
        matrix_rows.append([LABELS[name], audit["matrix_n"], audit["excluded_covariates"],
                            *(show(age) for age in ages), STATUS[audit["status"]],
                            f"{primary['rank']}/{len(audit['columns'])}" if primary else "—",
                            show(primary.get("relative_residual")), show(primary.get("condition")),
                            show(primary.get("variance_factor")), concentration,
                            ", ".join(audit["singleton_sites"]) or "—"])
        for result in audit["diagnostics"]:
            sensitivity.append([LABELS[name], show(result["tolerance"]), result["rank"],
                                show(result["relative_residual"]),
                                "Sí" if result["estimable"] else "No"])

    endpoints = []
    for row in support:
        if row["scope"] == "pooled":
            group = (row["diagnosis"], row["sex"])
            local = [cell["n"] for cell in support if cell["scope"] == "site"
                     and all(cell[key] == row[key] for key in ("cohort", "endpoint", "diagnosis", "sex"))]
            endpoints.append([LABELS[row["cohort"]], row["endpoint"], GROUP_LABELS[GROUPS.index(group)],
                              f"[{row['age_lower']}, {row['age_upper_exclusive']})",
                              row["n"], f"{local.count(0)}/{len(local)}"])

    bounds = summary["configuration"]["age_window_inclusive"]
    window_text = f"[{bounds[0]}, {bounds[1]}] años" if bounds else "indefinida por ausencia de edades"
    provenance = summary["provenance"]
    versions = ", ".join(f"{name} {version}" for name, version in provenance["versions"].items())
    html = f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ABIDE I · Auditoría de diseño</title>
<style>
body {{font: 16px/1.55 system-ui,sans-serif; color:#172d39; max-width:1100px;
       margin:auto; padding:24px; overflow-wrap:anywhere}}
h1,h2 {{line-height:1.2}}
figure {{margin:2rem 0}}
img {{width:100%; height:auto}}
figcaption {{font-size:.92rem}}
.scroll {{overflow-x:auto}}
table {{width:100%; border-collapse:collapse; margin:1rem 0; font-size:.9rem}}
th,td {{text-align:left; padding:.5em; border-bottom:1px solid #b7c8d3; vertical-align:top}}
thead {{background:#e5f0f4}}
code {{font-size:.9em}}
</style>
</head>
<body>
<h1>¿Qué comparaciones permite el diseño de ABIDE I?</h1>
<p>Auditoría descriptiva de covariables del derivado bilateral de grosor cortical.
El contraste Θ compara el cambio entre dos edades de la diferencia ASD–control
entre los sexos registrados. La edad se observó transversalmente.</p>
<h2>Poblaciones e integridad</h2>
<p>La ventana candidata agrupada P10–P90 es {escape(window_text)}.
La sensibilidad anatómica requiere que ambos revisores registren OK y se aplica
a las completas. Las evaluaciones corresponden a la anatomía original.
La tabla conserva faltantes y categorías sin recuento, y el flujo comienza
con las personas que ya tienen archivos de ambos hemisferios.</p>
<div class="scroll" tabindex="0" role="region" aria-label="Conteos y exclusiones">
{table(("Población", "n", *GROUP_LABELS, "Grupo faltante", "Covariables faltantes", "Exclusiones desde la población de origen"), flow_rows)}
</div>
{figure(output, "participant_flow", "Recuentos por población, detallados en la tabla anterior.", "Fuente: flow.csv.")}
<h2>Soporte observado</h2>
<p>El mapa por sitio imprime los ceros y el mapa por edad los muestra en gris. Los bins
de edad son de dos años, con límite inferior incluido y superior excluido.
Las dos figuras muestran los cuatro grupos con códigos observados. Los casos
sin grupo o edad se detallan en las tablas de salida.</p>
{figure(output, "site_groups", "Mapa de conteos por sitio y grupo con ceros explícitos.", "Fuente: site_groups.csv, población de 68 regiones válidas.", 650)}
{figure(output, "age_support", "Mapas por grupo con una fila agrupada y una fila por sitio.", "Fuente: age_bins.csv, población de 68 regiones válidas con edades observadas.", 940)}
<h2>Diagnóstico del contraste</h2>
<p>El diagnóstico usa edad lineal centrada y escalada, interacciones jerárquicas,
interceptos de sitio y las filas con las cuatro covariables observadas.
Los pesos de sitio son sus proporciones totales en cada matriz. Los sitios con
una sola persona se conservan y se señalan en la tabla. Las edades a0
y a1 son P25 y P75 redondeados a una décima. La ventana y el filtro cambian
la población, las edades y los pesos.</p>
<div class="scroll" tabindex="0" role="region" aria-label="Diagnóstico principal">
{table(("Población", "n matriz", "Exclusiones", "a0", "a1", "Estado", "Rango/columnas", "Residuo relativo", "Condición", "Σh²", "Mayor concentración por sitio", "Sitios con una persona"), matrix_rows)}
</div>
<p>La estimabilidad verifica que el contraste pertenece al espacio fila de la
matriz bajo el modelo compartido y la tolerancia especificada. Los bins vacíos
muestran dónde el contraste depende de ese modelo para combinar sitios o
extrapolar. Σh² es un factor de varianza con errores independientes de
varianza unitaria. La precisión real y la cobertura de intervalos siguen abiertas.</p>
<h3>Sensibilidad numérica</h3>
<div class="scroll" tabindex="0" role="region" aria-label="Sensibilidad numérica">
{table(("Población", "Tolerancia relativa", "Rango", "Residuo relativo", "Estimable"), sensitivity)}
</div>
<h3>Recuentos en los bins de a0 y a1</h3>
<p>Las celdas se cuentan con las filas de la matriz. El denominador de sitios incluye
todos los sitios observados con nombre en el derivado bilateral. La pertenencia
a un bin describe soporte local discretizado y la densidad continua queda abierta.</p>
<div class="scroll" tabindex="0" role="region" aria-label="Recuentos a las edades del contraste">
{table(("Población", "Extremo", "Grupo", "Bin", "n agrupado", "Sitios con cero / total"), endpoints)}
</div>
<h2>Procedencia</h2>
<p>Fuente de datos: <a href="https://fcon_1000.projects.nitrc.org/indi/abide/abide_I.html">ABIDE I</a>.
Derivado local: <code>{escape(provenance["input_name"])}</code>.
SHA-256: <code>{escape(provenance["input_sha256"])}</code>.
Generación UTC: {escape(provenance["generated_on_utc"])}.
Entorno: {escape(versions)}.</p>
<p><code>summary.json</code> registra la configuración y las comprobaciones.
<code>contrast_diagnostics.csv</code>, <code>endpoint_support.csv</code> y
<code>contrast_concentration.csv</code> contienen el detalle numérico.
La auditoría empleó covariables y banderas, sin ajustar resultados corticales.</p>
</body>
</html>
"""
    (output / "report.html").write_text(html, encoding="utf-8")


def verify_contrast_outputs(audits, support, shares):
    grouped = Counter()
    local = Counter()
    for row in support:
        key = (row["cohort"], row["endpoint"], row["diagnosis"], row["sex"])
        (grouped if row["scope"] == "pooled" else local)[key] += row["n"]
    if grouped != local:
        raise ValueError("Los recuentos locales y agrupados de los extremos no coinciden.")
    totals = Counter()
    for row in shares:
        totals[row["cohort"], row["scope"]] += row["share"]
    for cohort, audit in audits.items():
        if audit["status"] == "estimable":
            for scope in ("site", "group"):
                if not isclose(totals[cohort, scope], 1.0, abs_tol=1e-12):
                    raise ValueError(f"La concentración de {cohort} no suma uno por {scope}.")
