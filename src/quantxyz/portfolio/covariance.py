"""Covariance estimators for bounded portfolio research.

All functions operate on a matrix whose rows are observations and whose columns
are assets. They are deterministic and do not claim that an estimator is
superior out of sample.
"""

from __future__ import annotations

import numpy as np


def _observations(returns: np.ndarray) -> np.ndarray:
    values = np.asarray(returns, dtype=float)
    if values.ndim != 2 or values.shape[0] < 2 or values.shape[1] == 0:
        raise ValueError("returns must have at least two rows and one asset column")
    if not np.isfinite(values).all():
        raise ValueError("returns must contain only finite values")
    return values


def sample_covariance(returns: np.ndarray) -> np.ndarray:
    """Estimate the unbiased sample covariance matrix."""
    values = _observations(returns)
    covariance = np.asarray(np.cov(values, rowvar=False, ddof=1), dtype=float)
    return np.atleast_2d(covariance)


def diagonal_shrinkage_covariance(
    returns: np.ndarray,
    *,
    intensity: float = 0.1,
) -> np.ndarray:
    """Shrink sample covariance toward a constant diagonal target.

    The target is the mean sample variance times the identity matrix. The
    returned matrix is (1 - intensity) * sample + intensity * target.
    """
    if not np.isfinite(intensity) or not 0.0 <= intensity <= 1.0:
        raise ValueError("intensity must lie between zero and one")
    sample = sample_covariance(returns)
    target = np.eye(sample.shape[0], dtype=float) * float(np.trace(sample) / sample.shape[0])
    return (1.0 - intensity) * sample + intensity * target


def covariance_diagnostics(covariance: np.ndarray) -> dict[str, float]:
    """Return deterministic spectral diagnostics for a symmetric covariance matrix."""
    matrix = np.asarray(covariance, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] == 0 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("covariance must be a non-empty square matrix")
    if not np.isfinite(matrix).all() or not np.allclose(matrix, matrix.T):
        raise ValueError("covariance must be finite and symmetric")
    eigenvalues = np.linalg.eigvalsh(matrix)
    maximum = float(eigenvalues[-1])
    minimum = float(eigenvalues[0])
    condition = float("inf") if minimum <= 0.0 else maximum / minimum
    return {
        "condition_number": condition,
        "minimum_eigenvalue": minimum,
        "maximum_eigenvalue": maximum,
        "trace": float(np.trace(matrix)),
        "rank": float(np.linalg.matrix_rank(matrix)),
    }
