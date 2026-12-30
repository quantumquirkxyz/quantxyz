"""Numerical linear-algebra primitives with explicit validation."""

from __future__ import annotations

import numpy as np


def condition_number(matrix: np.ndarray) -> float:
    """Return the 2-norm condition number of a finite two-dimensional matrix."""
    array = np.asarray(matrix, dtype=float)
    if array.ndim != 2 or array.shape[0] == 0 or array.shape[1] == 0:
        raise ValueError("matrix must be a non-empty two-dimensional array")
    if not np.isfinite(array).all():
        raise ValueError("matrix must contain only finite values")
    return float(np.linalg.cond(array, p=2))


def cholesky_factor(matrix: np.ndarray) -> np.ndarray:
    """Return the lower Cholesky factor of a symmetric positive-definite matrix."""
    array = np.asarray(matrix, dtype=float)
    if array.ndim != 2 or array.shape[0] != array.shape[1]:
        raise ValueError("matrix must be square")
    if not np.allclose(array, array.T, rtol=1e-10, atol=1e-12):
        raise ValueError("matrix must be symmetric")
    if not np.isfinite(array).all():
        raise ValueError("matrix must contain only finite values")
    return np.linalg.cholesky(array)


def qr_factor(matrix: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return the reduced QR factorization of a finite two-dimensional matrix."""
    array = np.asarray(matrix, dtype=float)
    if array.ndim != 2 or array.shape[0] < array.shape[1]:
        raise ValueError("matrix must be two-dimensional with rows >= columns")
    if not np.isfinite(array).all():
        raise ValueError("matrix must contain only finite values")
    q, r = np.linalg.qr(array, mode="reduced")
    return np.asarray(q), np.asarray(r)
