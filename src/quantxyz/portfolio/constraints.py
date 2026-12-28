"""Small, explicit portfolio-risk primitives."""

from __future__ import annotations

import numpy as np


def validate_long_only_weights(weights: np.ndarray, tolerance: float = 1e-10) -> None:
    """Validate fully invested long-only weights."""
    values = np.asarray(weights, dtype=float)
    if values.ndim != 1 or values.size == 0 or not np.isfinite(values).all():
        raise ValueError("weights must be a finite non-empty vector")
    if np.any(values < -tolerance):
        raise ValueError("long-only weights cannot be negative")
    if not np.isclose(values.sum(), 1.0, atol=tolerance):
        raise ValueError("weights must sum to one")


def portfolio_variance(weights: np.ndarray, covariance: np.ndarray) -> float:
    """Return w^T Sigma w after validating dimensions and finiteness."""
    values = np.asarray(weights, dtype=float)
    matrix = np.asarray(covariance, dtype=float)
    if values.ndim != 1 or matrix.shape != (values.size, values.size):
        raise ValueError("covariance dimensions must match weights")
    if not np.isfinite(matrix).all() or not np.allclose(matrix, matrix.T):
        raise ValueError("covariance must be finite and symmetric")
    validate_long_only_weights(values)
    return float(values @ matrix @ values)
