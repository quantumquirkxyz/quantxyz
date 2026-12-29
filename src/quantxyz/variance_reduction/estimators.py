"""Antithetic and control-variate Monte Carlo estimators."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class ControlVariateResult:
    """Estimate, uncertainty, and fitted control coefficient."""

    estimate: float
    standard_error: float
    coefficient: float
    samples: int


def antithetic_expectation(
    payoff: Callable[[np.ndarray], np.ndarray],
    *,
    samples: int,
    seed: int,
) -> dict[str, float]:
    """Estimate ``E[payoff(Z)]`` using paired standard-normal draws ``Z,-Z``.

    The payoff must accept a one-dimensional vector and return one value per
    draw.  The returned standard error is computed from the paired averages,
    so the effective independent sample count is ``samples``.
    """
    if samples <= 1:
        raise ValueError("samples must be greater than one")
    rng = np.random.default_rng(seed)
    draws = rng.standard_normal(samples)
    values = _finite_vector(payoff(draws), samples)
    reflected = _finite_vector(payoff(-draws), samples)
    paired = 0.5 * (values + reflected)
    return {
        "estimate": float(paired.mean()),
        "standard_error": float(paired.std(ddof=1) / np.sqrt(samples)),
        "samples": float(samples),
    }


def control_variate_expectation(
    target: np.ndarray,
    control: np.ndarray,
    known_control_mean: float,
) -> ControlVariateResult:
    """Estimate a target mean using a control with a known expectation.

    The coefficient is estimated by OLS on the same sample,
    ``beta = Cov(Y, C) / Var(C)``, and the adjusted observations are
    ``Y - beta(C - E[C])``.  This is valid only when the control mean is known
    independently of the sample used for estimation.
    """
    values = np.asarray(target, dtype=float)
    controls = np.asarray(control, dtype=float)
    if values.ndim != 1 or controls.ndim != 1 or values.size != controls.size or values.size <= 1:
        raise ValueError("target and control must be equal-length vectors with at least two values")
    if not np.isfinite(values).all() or not np.isfinite(controls).all():
        raise ValueError("target and control must be finite")
    centered = controls - controls.mean()
    variance = float(np.dot(centered, centered) / (values.size - 1))
    if variance == 0.0:
        raise ValueError("control must have non-zero sample variance")
    coefficient = float(np.cov(values, controls, ddof=1)[0, 1] / variance)
    adjusted = values - coefficient * (controls - known_control_mean)
    return ControlVariateResult(
        estimate=float(adjusted.mean()),
        standard_error=float(adjusted.std(ddof=1) / np.sqrt(values.size)),
        coefficient=coefficient,
        samples=int(values.size),
    )


def _finite_vector(values: np.ndarray, size: int) -> np.ndarray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size != size or not np.isfinite(result).all():
        raise ValueError("payoff must return a finite vector matching the draws")
    return result
