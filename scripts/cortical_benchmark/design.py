"""ABIDE I input, frozen populations and inspected design matrices."""

import csv
import hashlib
import io
from collections import Counter
from dataclasses import dataclass
from decimal import Decimal

import numpy as np

from scripts.seminar_mvp.cohorts import GROUPS, Participant, read_input
from scripts.seminar_mvp.contrast import (
    concentration, design_and_contrast, endpoint_support, svd_diagnostics,
)

from .models import REGIONS, FitFailure

REGIONAL_TARGETS = (
    "lh_superiorfrontal_thickness_mm",
    "lh_superiortemporal_thickness_mm",
    "rh_precuneus_thickness_mm",
)
WIDE = (11.6, 20.0)
SHORT = (13.5, 17.3)


@dataclass(frozen=True)
class Population:
    rows: tuple
    indices: np.ndarray
    singleton_sites: tuple

    @classmethod
    def from_rows(cls, rows, indices=None):
        indices = np.arange(len(rows)) if indices is None else np.asarray(indices)
        counts = Counter(row.site for row in rows)
        keep = np.array([counts[row.site] >= 2 for row in rows], dtype=bool)
        return cls(tuple(row for row, include in zip(rows, keep) if include),
                   indices[keep], tuple(sorted(site for site, n in counts.items() if n == 1)))

    def restricted(self):
        keep = [i for i, row in enumerate(self.rows) if 12 <= row.age < 22]
        return self.from_rows([self.rows[i] for i in keep], self.indices[keep])

    def balanced(self):
        rows = []
        for site in sorted({row.site for row in self.rows}):
            ages = [float(row.age) for row in self.rows if row.site == site]
            k = (len(ages) + 3) // 4
            quantiles = np.quantile(ages, (np.arange(k) + 0.5) / k, method="linear")
            for age in quantiles:
                for group in GROUPS:
                    rows.append(Participant(site, group, Decimal(str(age)), True, False, "missing"))
        return self.from_rows(rows)


@dataclass(frozen=True)
class Design:
    population: Population
    joint: np.ndarray
    contrast: np.ndarray
    columns: tuple
    sites: np.ndarray
    weights: dict
    center: float
    scale: float
    endpoints: tuple

    @property
    def x(self):
        return self.joint[:, :len(self.columns) - len(self.weights) + 1]

    def protection(self, method):
        if method not in ("H0", "H1"):
            raise ValueError("Unknown ComBat comparator")
        allowed = ("age", "female", "asd", "age2")
        indices = [i for i in range(1, self.x.shape[1])
                   if method == "H1" or self.columns[i] in allowed]
        batches = np.eye(len(self.weights))[self.sites]
        return (np.column_stack((batches, self.x[:, indices])),
                (*[f"site:{key}" for key in self.weights],
                 *[self.columns[i] for i in indices]))

    def audit(self, contrast_index):
        rows = self.population.rows
        target = self.endpoints[contrast_index]
        support = endpoint_support(rows, self.weights, target)
        diagnostics, spectrum, h = svd_diagnostics(self.joint, self.contrast[contrast_index])
        shares = concentration(rows, h)
        peak = max((item for item in shares if item["scope"] == "site"),
                   key=lambda item: item["share"], default=None)
        site_peak = peak["share"] if peak else None
        pooled = {(cell["endpoint"], cell["diagnosis"], cell["sex"]): cell["n"]
                  for cell in support if cell["scope"] == "pooled"}
        empty_after_removal = sorted({
            cell["site"] for cell in support if cell["scope"] == "site" and cell["n"]
            and cell["n"] == pooled[cell["endpoint"], cell["diagnosis"], cell["sex"]]
        })
        min_cell = min(pooled.values())
        return dict(
            rows=len(rows), sites=len(self.weights), weights=self.weights, endpoints=target,
            removed_singletons=self.population.singleton_sites, diagnostics=diagnostics,
            support=support, singular_values=spectrum, concentration=shares,
            peak_site_share=site_peak, peak_site=peak["site"] if peak else None,
            minimum_pooled_count=min_cell,
            supports_count=min_cell >= 5,
            supports_condition=(diagnostics[0]["condition"] != "infinite"
                                and diagnostics[0]["condition"] <= 100),
            supports_concentration=site_peak is not None and site_peak <= 0.50,
            empty_after_removal=empty_after_removal,
            fragile_support=min_cell == 0 or bool(empty_after_removal),
        )


def build_design(population, endpoints, *, quadratic=False):
    rows = population.rows
    counts = Counter(row.site for row in rows)
    if len(counts) < 2:
        raise FitFailure("fewer_than_two_sites")
    weights = {site: counts[site] / len(rows) for site in sorted(counts)}
    names = list(weights)
    site_to_index = {site: i for i, site in enumerate(names)}
    sites = np.array([site_to_index[row.site] for row in rows])
    ages = np.array(sorted(float(row.age) for row in rows))
    center = float(ages.mean())
    scale = float(ages.std()) or 1.0
    contrasts = []
    for pair in endpoints:
        matrix, target, columns = design_and_contrast(
            rows, pair, center, scale, weights, names[0], quadratic=quadratic,
        )
        contrasts.append(target)
    return Design(population, matrix, np.stack(contrasts), tuple(columns),
                  sites, weights, center, scale, tuple(endpoints))


def read_abide(path, *, outcomes=False):
    rows, digest = read_input(path)
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Input changed during validation")
    with io.StringIO(data.decode("utf-8-sig"), newline="") as stream:
        table = csv.DictReader(stream)
        regions = tuple(sorted(name for name in table.fieldnames if name.endswith("_thickness_mm")))
        if (len(regions) != REGIONS or not set(REGIONAL_TARGETS).issubset(regions)
                or any(sum(name.startswith(hemi) for name in regions) != 34 for hemi in ("lh_", "rh_"))):
            raise ValueError("Expected 34 cortical regions per hemisphere")
        records = list(table)
    eligible = sorted(
        (i for i, row in enumerate(rows) if row.complete and not row.invalid and not any(row.missing())),
        key=lambda i: (rows[i].site, records[i]["SUB_ID"], records[i]["FILE_ID"]),
    )
    population = Population.from_rows([rows[i] for i in eligible], eligible)
    values = None
    if outcomes:
        values = np.array([[float(records[i][name]) for name in regions] for i in population.indices])
        if not np.isfinite(values).all() or np.any(values <= 0):
            raise ValueError("Thickness values contradict integrity flags")
    return population, regions, values, digest
