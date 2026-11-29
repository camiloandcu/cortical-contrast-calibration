"""Static figures drawn from the exported aggregates."""

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import FuncNorm, LinearSegmentedColormap

from .cohorts import GROUP_LABELS, GROUPS

LABELS = {
    "bilateral": "Derivado bilateral",
    "complete": "68 regiones válidas",
    "age_window": "Ventana P10–P90",
    "anatomical_sensitivity": "Sensibilidad anatómica",
}


def save(figure, output, name):
    try:
        figure.savefig(output / f"{name}.png", dpi=160)
        figure.savefig(output / f"{name}.svg", metadata={"Date": None})
    finally:
        plt.close(figure)


def flow_figure(flow, output):
    names = list(LABELS)
    counts = [flow[name]["included"] for name in names]
    figure, axis = plt.subplots(figsize=(8, 3.4), layout="constrained")
    axis.barh(list(LABELS.values()), counts, color=["#244462", "#307275", "#529b9e", "#529b9e"])
    axis.invert_yaxis()
    axis.set_xlim(0, max(counts) * 1.12)
    axis.bar_label(axis.containers[0], padding=5, fontweight="bold")
    axis.set(xlabel="Personas", title="Flujo desde el derivado bilateral")
    figure.suptitle("La ventana y el filtro anatómico se aplican por separado a las completas",
                    fontsize=10)
    save(figure, output, "participant_flow")


def site_figure(site_counts, output):
    table = {
        (row["site"], (row["diagnosis"], row["sex"])): row["n"]
        for row in site_counts if row["cohort"] == "complete"
    }
    sites = sorted({site for site, _ in table})
    values = np.array([[table[site, group] for group in GROUPS] for site in sites])
    figure, axis = plt.subplots(figsize=(8, 1.8 + len(sites) * .27), layout="constrained")
    image = axis.imshow(values, aspect="auto", cmap="Blues", vmin=0, vmax=max(1, int(values.max())))
    for (y, x), n in np.ndenumerate(values):
        rgb = np.array(image.cmap(image.norm(n))[:3])
        linear = np.where(rgb <= .04045, rgb / 12.92, ((rgb + .055) / 1.055) ** 2.4)
        luminance = linear @ np.array([.2126, .7152, .0722])
        axis.text(x, y, n, ha="center", va="center", fontsize=8,
                  color="black" if luminance >= .179 else "white")
    axis.set_xticks(range(len(GROUPS)), GROUP_LABELS, rotation=15, ha="right")
    axis.set_yticks(range(len(sites)), [site or "Sitio faltante" for site in sites])
    axis.set_title("Sitio × grupo · completas con 68 regiones válidas")
    save(figure, output, "site_groups")


def age_figure(age_counts, bins, output):
    table = {
        (row["site"], (row["diagnosis"], row["sex"]), row["age_lower"]): row["n"]
        for row in age_counts if row["cohort"] == "complete"
    }
    sites = sorted({site for site, _, _ in table})
    figure, axes = plt.subplots(2, 2, figsize=(13, 3.2 + len(sites) * .42),
                               sharex=True, sharey=True, layout="constrained")
    if bins:
        arrays = []
        for group in GROUPS:
            local = np.array([[table[site, group, lower] for lower in bins] for site in sites])
            arrays.append(np.vstack([local.sum(axis=0), local]))
        maximum = max(2, max(int(values.max()) for values in arrays))
        norm = FuncNorm((np.log1p, np.expm1), vmin=1, vmax=maximum)
        blue = plt.get_cmap("Blues")(np.linspace(.34, 1, 128))
        palette = LinearSegmentedColormap.from_list("positive_counts", blue)
        palette.set_bad("#eeeae3")
        for axis, title, values in zip(axes.flat, GROUP_LABELS, arrays):
            positive = np.ma.masked_equal(values, 0)
            image = axis.imshow(positive, aspect="auto", cmap=palette, norm=norm)
            axis.axhline(.5, color="#566270", linewidth=.8)
            axis.set_title(title)
            axis.set_yticks(range(len(sites) + 1), ["Agrupado", *[s or "Sitio faltante" for s in sites]],
                           fontsize=8)
            tick_step = max(1, len(bins) // 10)
            axis.set_xticks(range(0, len(bins), tick_step), bins[::tick_step], fontsize=8)
        colorbar = figure.colorbar(image, ax=axes, pad=.02, shrink=.7)
        colorbar.set_label("Personas por bin · escala log(1 + n)")
        colorbar.set_ticks([n for n in (1, 2, 5, 10, 20, 50, 100, 200) if n <= maximum])
    else:
        for axis, title in zip(axes.flat, GROUP_LABELS):
            axis.set_title(title)
            axis.text(.5, .5, "Sin edades observadas", ha="center", transform=axis.transAxes)
            axis.set_axis_off()
    figure.supxlabel("Edad al comienzo del bin de 2 años")
    figure.suptitle("Distribución agrupada y por sitio · completas con 68 regiones válidas\n"
                    "Las celdas grises representan cero observaciones")
    save(figure, output, "age_support")


def write_figures(flow, site_counts, age_counts, bins, output):
    with plt.rc_context({"svg.hashsalt": "abide1-seminar-audit", "font.family": "DejaVu Sans"}):
        flow_figure(flow, output)
        site_figure(site_counts, output)
        age_figure(age_counts, bins, output)
