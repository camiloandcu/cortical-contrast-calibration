"""One-step GLS and the common final OLS fit."""

from dataclasses import dataclass
from statistics import NormalDist

import numpy as np
from scipy.stats import t

REGIONS = 68
ALPHAS = (0.05, 0.05 / 3)
CUTOFF = 1e-10


class FitFailure(ValueError):
    """A numerical or operational failure with a stable reportable code."""


@dataclass(frozen=True)
class Estimate:
    point: np.ndarray
    standard_error: np.ndarray
    degrees_of_freedom: int | None = None

    def intervals(self):
        critical = np.array([
            NormalDist().inv_cdf(1 - alpha / 2) if self.degrees_of_freedom is None
            else t.ppf(1 - alpha / 2, self.degrees_of_freedom)
            for alpha in ALPHAS
        ])
        width = critical[:, None, None] * self.standard_error
        return np.stack((self.point - width, self.point + width), axis=-1)


@dataclass(frozen=True)
class GLSFit:
    estimate: Estimate
    mean: np.ndarray
    site_variance: np.ndarray
    status: np.ndarray
    active_bounds: np.ndarray
    iterations: np.ndarray
    coefficients: np.ndarray


def require_full_rank(matrix):
    singular = np.linalg.svd(matrix, compute_uv=False)
    if len(singular) != matrix.shape[1] or singular[-1] <= CUTOFF * singular[0]:
        raise FitFailure("rank_incompatible")


def ols(matrix, outcome, contrasts):
    """Return joint coefficients, fitted values and classical Student intervals."""
    require_full_rank(matrix)
    df = len(matrix) - matrix.shape[1]
    if df <= 0:
        raise FitFailure("no_residual_degrees_of_freedom")
    q, r = np.linalg.qr(matrix)
    beta = np.linalg.solve(r, q.T @ outcome)
    mean = matrix @ beta
    residual_variance = np.sum((outcome - mean) ** 2, axis=0) / df
    representer = np.linalg.solve(r.T, contrasts.T)
    se = np.sqrt(np.sum(representer**2, axis=0)[:, None] * residual_variance)
    return beta, mean, Estimate(contrasts @ beta, se, df)


def validate_outcomes(outcome, n):
    if outcome.shape != (n, REGIONS):
        raise FitFailure("expected_68_regions")
    if not np.isfinite(outcome).all():
        raise FitFailure("nonfinite_outcome")


def gls(matrix, outcome, contrasts, sites, *, max_iterations=200):
    """Fit the bounded site variances separately for each cortical region."""
    validate_outcomes(outcome, len(matrix))
    _, initial_mean, _ = ols(matrix, outcome, contrasts)
    initial_scale = np.mean((outcome - initial_mean) ** 2, axis=0)
    tolerance = (np.finfo(float).eps**2 * np.mean(outcome**2, axis=0)
                 * max(matrix.shape))
    counts = np.bincount(sites)
    membership = np.eye(len(counts))[sites].T
    if np.any(counts < 2):
        raise FitFailure("singleton_site")
    status = np.full(REGIONS, "max_iterations", dtype="<U32")
    status[(initial_scale <= tolerance) | ~np.isfinite(initial_scale)] = "degenerate_initial_variance"
    beta = np.full((matrix.shape[1], REGIONS), np.nan)
    variances = np.full((len(counts), REGIONS), np.nan)
    se = np.full((len(contrasts), REGIONS), np.nan)
    active_bounds = np.zeros(REGIONS, dtype=bool)
    iterations = np.zeros(REGIONS, dtype=int)
    remaining = np.flatnonzero(status == "max_iterations")
    current = np.broadcast_to(initial_scale, variances.shape).copy()

    # Site-specific sufficient statistics avoid building a weighted matrix
    # for each of 68 independent GLS fits on every iteration.
    gram = np.stack([matrix[sites == site].T @ matrix[sites == site]
                     for site in range(len(counts))])
    cross = np.stack([matrix[sites == site].T @ outcome[sites == site]
                      for site in range(len(counts))])
    for iteration in range(1, max_iterations + 1):
        if not remaining.size:
            break
        iterations[remaining] = iteration
        weights = 1 / current[:, remaining]
        precision = np.einsum("sr,spq->rpq", weights, gram)
        rhs = np.einsum("sr,spr->rp", weights, cross[:, :, remaining])
        fitted_beta = np.linalg.solve(precision, rhs[..., None])[..., 0].T
        residual = outcome[:, remaining] - matrix @ fitted_beta
        updated = (membership @ residual**2) / counts[:, None]
        lower = initial_scale[remaining] * 1e-4
        upper = initial_scale[remaining] * 1e4
        bounded = np.clip(updated, lower, upper)
        finite = np.isfinite(bounded).all(axis=0) & np.isfinite(updated).all(axis=0)
        converged = finite & (np.max(np.abs(np.log(bounded) - np.log(current[:, remaining])),
                                     axis=0) <= 1e-6)
        status[remaining[~finite]] = "nonfinite_fit"
        status[remaining[converged]] = "ok"
        active_bounds[remaining[converged]] = np.any(
            (bounded[:, converged] == lower[converged])
            | (bounded[:, converged] == upper[converged]), axis=0)
        current[:, remaining] = bounded
        remaining = remaining[finite & ~converged]
    valid = status == "ok"
    if valid.any():
        weights = 1 / current[:, valid]
        precision = np.einsum("sr,spq->rpq", weights, gram)
        rhs = np.einsum("sr,spr->rp", weights, cross[:, :, valid])
        beta[:, valid] = np.linalg.solve(precision, rhs[..., None])[..., 0].T
        variances[:, valid] = current[:, valid]
        transformed = np.linalg.solve(
            precision, np.broadcast_to(contrasts.T, (valid.sum(), *contrasts.T.shape)))
        se[:, valid] = np.sqrt(np.einsum("qp,rpq->qr", contrasts, transformed))
    return GLSFit(Estimate(contrasts @ beta, se), matrix @ beta,
                  variances, status, active_bounds, iterations, beta)
