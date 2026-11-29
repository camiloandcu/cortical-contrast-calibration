"""Apply the three comparators to each study and its shared bootstrap tables."""

from collections import Counter
from dataclasses import dataclass

import numpy as np

from . import combat
from .generation import bootstrap_draw, fit_reference, validate_phase
from .models import ALPHAS, REGIONS, FitFailure, gls

METHODS = ("E1", "H0", "H1")


@dataclass(frozen=True)
class StudyFit:
    point: np.ndarray
    conventional: np.ndarray
    status: np.ndarray
    fitted_gls: object


def fit_study(design, outcome):
    shape = (len(METHODS), len(design.contrast), REGIONS)
    point = np.full(shape, np.nan)
    conventional = np.full((len(METHODS), len(ALPHAS), *shape[1:], 2), np.nan)
    status = np.empty((len(METHODS), REGIONS), dtype="<U64")
    fitted = None
    for i, method in enumerate(METHODS):
        try:
            if method == "E1":
                fitted = gls(design.joint, outcome, design.contrast, design.sites)
                estimate = fitted.estimate
                codes = fitted.status
            else:
                estimate = combat.estimate(outcome, design, method)
                codes = np.full(REGIONS, "ok")
            intervals = estimate.intervals()
            finite = (np.isfinite(estimate.point).all(axis=0)
                      & np.isfinite(intervals).all(axis=(0, 1, 3)))
            codes = np.where((codes == "ok") & ~finite, "nonfinite_fit", codes)
            valid = codes == "ok"
            point[i][:, valid] = estimate.point[:, valid]
            conventional[i][:, :, valid] = intervals[:, :, valid]
        except (FitFailure, np.linalg.LinAlgError) as error:
            code = str(error) if isinstance(error, FitFailure) else "linear_algebra_failed"
            codes = np.full(REGIONS, code)
        status[i] = codes
    return StudyFit(point, conventional, status, fitted)


def bootstrap_intervals(estimate, bootstrap_points, plugin_truth):
    """Compute basic and plug-in error intervals at both nominal levels."""
    if not len(bootstrap_points):
        raise ValueError("Bootstrap requires at least one attempted draw")
    valid = np.isfinite(bootstrap_points).sum(axis=0)
    eligible = (valid * 100 >= 95 * len(bootstrap_points)) & np.isfinite(estimate)
    basic = np.full((len(METHODS), len(ALPHAS), *estimate.shape[1:], 2), np.nan)
    corrected = np.full_like(basic, np.nan)
    if eligible.any():
        probabilities = [q for alpha in ALPHAS for q in (1 - alpha / 2, alpha / 2)]
        points = bootstrap_points[:, eligible]
        quantiles = np.nanquantile(np.where(np.isfinite(points), points, np.nan),
                                   probabilities, axis=0)
        m, l, r = np.nonzero(eligible)
        for i in range(len(ALPHAS)):
            endpoints = quantiles[2 * i:2 * i + 2].T
            basic[m, i, l, r] = 2 * estimate[eligible, None] - endpoints
            corrected[m, i, l, r] = (estimate[eligible, None]
                                     + plugin_truth[l, r, None] - endpoints)
    return basic, corrected, valid


@dataclass(frozen=True)
class BootstrapFits:
    observed: StudyFit
    points: np.ndarray
    plugin_truth: np.ndarray
    failures: tuple
    reference_failure: str | None = None


def bootstrap_study(design, outcome, phase, scenario, external, samples):
    validate_phase(scenario, phase)
    if samples <= 0:
        raise ValueError("Bootstrap requires at least one attempted draw")
    observed = fit_study(design, outcome)
    points = np.full((samples, *observed.point.shape), np.nan)
    failures = tuple(Counter() for _ in METHODS)
    try:
        if observed.fitted_gls is None:
            raise FitFailure("reference_gls_failed")
        reference, fitted = fit_reference(design, outcome, observed.fitted_gls)
    except FitFailure as error:
        truth = np.full(observed.point.shape[1:], np.nan)
        return BootstrapFits(observed, points, truth, failures, str(error))
    for i in range(samples):
        table = bootstrap_draw(reference, fitted, design, phase, scenario, external, i + 1)
        result = fit_study(design, table)
        points[i] = result.point
        for target, codes in zip(failures, result.status):
            target.update(Counter(codes[codes != "ok"]))
    return BootstrapFits(observed, points, fitted.estimate.point, failures)
