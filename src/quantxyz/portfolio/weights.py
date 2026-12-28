"""Small, model-agnostic portfolio calculations."""

from __future__ import annotations

import numpy as np


def _vector(values: np.ndarray, name: str) -> np.ndarray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size == 0 or not np.isfinite(result).all():
        raise ValueError(f"{name} must be a non-empty finite vector")
    return result


def validate_weights(weights: np.ndarray, *, tolerance: float = 1e-10) -> None:
    """Require long-only weights on the unit simplex."""
    values = _vector(weights, "weights")
    if np.any(values < -tolerance) or not np.isclose(values.sum(), 1.0, atol=tolerance):
        raise ValueError("weights must be non-negative and sum to one")


def portfolio_return(weights: np.ndarray, expected_returns: np.ndarray) -> float:
    """Return the weighted expected return."""
    values = _vector(weights, "weights")
    returns = _vector(expected_returns, "expected_returns")
    validate_weights(values)
    if values.size != returns.size:
        raise ValueError("weights and expected_returns must have equal length")
    return float(values @ returns)


def portfolio_variance(weights: np.ndarray, covariance: np.ndarray) -> float:
    """Return ``w.T @ covariance @ w`` after basic covariance checks."""
    values = _vector(weights, "weights")
    matrix = np.asarray(covariance, dtype=float)
    validate_weights(values)
    if matrix.shape != (values.size, values.size) or not np.isfinite(matrix).all():
        raise ValueError("covariance must be a finite square matrix matching weights")
    if not np.allclose(matrix, matrix.T):
        raise ValueError("covariance must be symmetric")
    variance = float(values @ matrix @ values)
    if variance < -1e-10:
        raise ValueError("covariance produces a negative portfolio variance")
    return max(0.0, variance)
