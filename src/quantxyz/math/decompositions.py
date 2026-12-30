"""Small, typed linear-algebra utilities with explicit numerical contracts."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np


def covariance_quadratic_form(
    weights: Sequence[float], covariance: Sequence[Sequence[float]]
) -> float:
    """Return w^T Sigma w after checking dimensions and symmetry."""
    w = np.asarray(weights, dtype=float)
    sigma = np.asarray(covariance, dtype=float)
    if w.ndim != 1 or sigma.shape != (w.size, w.size):
        raise ValueError("weights and covariance dimensions do not agree")
    if not np.allclose(sigma, sigma.T):
        raise ValueError("covariance matrix must be symmetric")
    return float(w @ sigma @ w)


def finite_difference_gradient(function, point: Sequence[float], step: float = 1e-6) -> np.ndarray:
    """Estimate a gradient with central differences."""
    if step <= 0:
        raise ValueError("step must be positive")
    x = np.asarray(point, dtype=float)
    gradient = np.empty_like(x)
    for index in range(x.size):
        plus = x.copy()
        minus = x.copy()
        plus[index] += step
        minus[index] -= step
        gradient[index] = (function(plus) - function(minus)) / (2.0 * step)
    return gradient
