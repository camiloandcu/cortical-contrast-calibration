"""Frozen scenario truths, independent random streams and bootstrap law."""

import hashlib
import json
from dataclasses import dataclass

import numpy as np

from .design import SHORT, WIDE, build_design
from .models import REGIONS, FitFailure, gls

ROOTS = {
    "control": "abide1-g1-control-v1",
    "pilot": "abide1-g1-piloto-v1",
    "evaluation": "abide1-g1-evaluacion-v1",
    "reserve": "abide1-g1-reserva-v1",
}
SCENARIOS = tuple(f"{block}{i:02d}" for block, n in
                  (("A", 8), ("B", 2), ("C", 2), ("D", 2), ("E", 2), ("R", 2))
                  for i in range(1, n + 1))
PILOT = SCENARIOS[:4]
RESERVED = SCENARIOS[14:]
PAIR = {"D01": "A03", "D02": "A04"}
SIGNS = np.where(np.arange(REGIONS) % 2 == 0, 1, -1)


def derive_seed(phase, scenario, external, internal, component):
    key = json.dumps([ROOTS[phase], scenario, external, internal, component],
                     separators=(",", ":"), ensure_ascii=True).encode("ascii")
    return int.from_bytes(hashlib.sha256(key).digest()[:16], "big")


def generator(phase, scenario, external, internal, component):
    return np.random.Generator(np.random.PCG64(derive_seed(
        phase, scenario, external, internal, component)))


@dataclass(frozen=True)
class Reference:
    midpoint: np.ndarray
    factor: np.ndarray
    relative_scale: np.ndarray
    sigma: np.ndarray


def covariance_factor(standardized_residuals, shrinkage=0.20):
    cov = np.cov(standardized_residuals, rowvar=False)
    diagonal = np.diag(cov)
    if np.any(diagonal <= 0) or not np.isfinite(cov).all():
        raise FitFailure("degenerate_covariance")
    regularized = (1 - shrinkage) * cov + shrinkage * np.diag(diagonal)
    try:
        return np.linalg.cholesky(regularized), np.sqrt(diagonal)
    except np.linalg.LinAlgError as error:
        raise FitFailure("covariance_factorization_failed") from error


def fit_reference(design, outcome, fitted=None):
    if fitted is None:
        fitted = gls(design.joint, outcome, design.contrast, design.sites)
    if not np.all(fitted.status == "ok"):
        raise FitFailure("reference_gls_failed")
    scale = np.sqrt(fitted.site_variance)
    scale /= np.exp(np.array(list(design.weights.values())) @ np.log(scale))
    factor, sigma = covariance_factor((outcome - fitted.mean) / scale[design.sites])
    return Reference(np.median(outcome, axis=0), factor, scale, sigma), fitted


def bootstrap_draw(reference, gls_fit, design, phase, scenario, external, internal):
    validate_phase(scenario, phase)
    if min(external, internal) < 1:
        raise ValueError("Bootstrap replica indices start at 1")
    errors = generator(phase, scenario, external, internal, "bootstrap-error").standard_normal(
        gls_fit.mean.shape) @ reference.factor.T
    return gls_fit.mean + reference.relative_scale[design.sites] * errors


@dataclass(frozen=True)
class Scenario:
    name: str
    phase: str
    observed: object
    design: object
    midpoint: np.ndarray
    sigma: np.ndarray
    factor: np.ndarray
    gamma: np.ndarray
    delta: np.ndarray
    source_size: int
    design_indices: np.ndarray

    def structural_mean(self, age, female, asd):
        standardized = (age - self.observed.center) / self.observed.scale
        age_from_lower = (age - WIDE[0]) / (WIDE[1] - WIDE[0])
        adversary = self.name[0] in ("C", "R")
        alternative = int(self.name[1:]) % 2 == 0
        common = -0.15 * standardized
        if adversary and not alternative:
            common += 0.20 * standardized**2
        interaction = 0.10
        if alternative:
            shape = np.sin(np.pi / 2 * age_from_lower) if adversary else age_from_lower
            interaction += 0.15 * SIGNS * shape
        return self.midpoint + self.sigma * (common + female * asd * interaction)

    def truth(self):
        output = []
        for a0, a1 in self.design.endpoints:
            change = np.zeros(REGIONS)
            for age, direction in ((a0, -1), (a1, 1)):
                for female, asd, sign in ((1, 1, 1), (1, 0, -1), (0, 1, -1), (0, 0, 1)):
                    change += direction * sign * self.structural_mean(age, female, asd)
            # m is common to the sites. The same total site weights apply
            # to all four groups, so their contributions sum to one.
            output.append(change * sum(self.design.weights.values()))
        return np.stack(output)

    def draw(self, external):
        if external < 1:
            raise ValueError("External replica indices start at 1")
        parent = PAIR.get(self.name, self.name)
        noise = generator(self.phase, parent, external, 0, "outer-error").standard_normal(
            (self.source_size, REGIONS))
        noise = noise[self.design_indices] @ self.factor.T
        mean = np.stack([self.structural_mean(float(row.age), row.group[1] == "2", row.group[0] == "1")
                         for row in self.design.population.rows])
        return mean + self.gamma[self.design.sites] + self.delta[self.design.sites] * noise


def validate_phase(name, phase):
    if name not in SCENARIOS or phase not in ROOTS:
        raise ValueError("Unknown scenario or phase")
    if phase == "pilot" and name not in PILOT:
        raise ValueError("Only A01–A04 may enter the pilot")
    if (name in RESERVED) != (phase == "reserve"):
        raise ValueError("Reserved scenarios require the reserved phase")


def create_scenario(name, phase, observed, population, reference, residuals, *, quadratic=False):
    validate_phase(name, phase)
    source = observed
    endpoints = (WIDE,)
    source_size = len(population.rows)
    indices = np.arange(source_size)
    if name in PAIR:
        restricted = population.restricted()
        positions = {int(index): i for i, index in enumerate(population.indices)}
        indices = np.array([positions[int(index)] for index in restricted.indices])
        design = build_design(restricted, (SHORT,), quadratic=quadratic)
    else:
        if name in ("A05", "A06", "A07", "A08"):
            balanced = population.balanced()
            design = build_design(balanced, endpoints, quadratic=quadratic)
            source = design
            source_size = len(balanced.rows)
            indices = np.arange(source_size)
        else:
            if name in ("A03", "A04", "C01", "C02"):
                endpoints = (WIDE, SHORT)
            design = build_design(population, endpoints, quadratic=quadratic)
    # D keeps the technical parameters of A, then selects the same sites.
    shape = (len(source.weights), REGIONS)
    gamma, delta = np.zeros(shape), np.ones(shape)
    parent = PAIR.get(name, name)
    if name not in ("A01", "A02", "A05", "A06"):
        weights = np.array(list(source.weights.values()))
        u = generator(phase, parent, 0, 0, "site-location").normal(size=shape)
        gamma = 0.40 * reference.sigma * (u - weights @ u)
        if not name.startswith("B"):
            v = generator(phase, parent, 0, 0, "site-scale").normal(size=shape)
            delta = np.exp(0.20 * (v - weights @ v))
    keep_sites = [list(source.weights).index(site) for site in design.weights]
    shrinkage = {"E": 1.0, "R": 0.60}.get(name[0])
    factor = (reference.factor if shrinkage is None
              else covariance_factor(residuals, shrinkage)[0])
    return Scenario(name, phase, observed, design, reference.midpoint,
                    reference.sigma, factor, gamma[keep_sites], delta[keep_sites],
                    source_size, indices)
