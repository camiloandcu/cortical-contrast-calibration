"""Inspectable parametric location/scale ComBat with bounded iteration."""

from dataclasses import dataclass

import numpy as np

from .models import FitFailure, ols, require_full_rank, validate_outcomes


@dataclass(frozen=True)
class CombatFit:
    adjusted: np.ndarray
    location: np.ndarray
    variance: np.ndarray
    iterations: int


def fit_combat(outcome, matrix, sites, *, max_iterations=200):
    validate_outcomes(outcome, len(sites))
    require_full_rank(matrix)
    membership = np.eye(len(np.bincount(sites)))[sites]
    if not np.array_equal(matrix[:, :membership.shape[1]], membership):
        raise FitFailure("misaligned_batch_design")
    counts = membership.sum(axis=0)[:, None]
    if np.any(counts < 2):
        raise FitFailure("singleton_site")

    beta = np.linalg.lstsq(matrix, outcome, rcond=None)[0]
    batches = len(counts)
    protected_mean = matrix[:, batches:] @ beta[batches:]
    grand_mean = (counts[:, 0] / len(sites)) @ beta[:batches]
    center = grand_mean + protected_mean
    scale_squared = np.mean((outcome - matrix @ beta) ** 2, axis=0)
    tolerance = (np.finfo(float).eps**2 * np.mean(outcome**2, axis=0)
                 * max(matrix.shape))
    if np.any(scale_squared <= tolerance) or not np.isfinite(scale_squared).all():
        raise FitFailure("degenerate_pooled_variance")
    scale = np.sqrt(scale_squared)
    standardized = (outcome - center) / scale
    gamma_hat = (membership.T @ standardized) / counts
    within_ss = membership.T @ (standardized - gamma_hat[sites]) ** 2
    delta_hat = within_ss / (counts - 1)
    gamma_bar = gamma_hat.mean(axis=1, keepdims=True)
    tau_squared = gamma_hat.var(axis=1, ddof=1, keepdims=True)
    delta_mean = delta_hat.mean(axis=1, keepdims=True)
    delta_var = delta_hat.var(axis=1, ddof=1, keepdims=True)
    if np.any(delta_hat <= 0) or np.any(delta_var <= 0):
        raise FitFailure("degenerate_combat_prior")
    a_prior = 2 + delta_mean**2 / delta_var
    b_prior = delta_mean * (a_prior - 1)
    gamma, delta = gamma_hat, delta_hat
    for iteration in range(1, max_iterations + 1):
        weight = counts * tau_squared
        gamma_next = (weight * gamma_hat + delta * gamma_bar) / (weight + delta)
        ss = within_ss + counts * (gamma_hat - gamma_next) ** 2
        delta_next = (ss / 2 + b_prior) / (counts / 2 + a_prior - 1)
        if (not np.isfinite(delta_next).all() or not np.isfinite(gamma_next).all()
                or np.any(delta_next <= 0)):
            raise FitFailure("nonfinite_combat_update")
        location_change = np.max(np.abs(gamma_next - gamma) / (1 + np.abs(gamma)))
        scale_change = np.max(np.abs(np.log(delta_next) - np.log(delta)))
        gamma, delta = gamma_next, delta_next
        if max(location_change, scale_change) <= 1e-8:
            adjusted = ((standardized - gamma[sites]) / np.sqrt(delta[sites])) * scale + center
            validate_outcomes(adjusted, len(sites))
            return CombatFit(adjusted, gamma, delta, iteration)
    raise FitFailure("combat_max_iterations")


def harmonize(outcome, matrix, sites, *, max_iterations=200):
    return fit_combat(outcome, matrix, sites, max_iterations=max_iterations).adjusted


def estimate(outcome, design, method):
    protected, _ = design.protection(method)
    fit = fit_combat(outcome, protected, design.sites)
    contrast = design.contrast[:, :design.x.shape[1]]
    return ols(design.x, fit.adjusted, contrast)[2], fit
