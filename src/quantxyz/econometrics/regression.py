"""Small ordinary-least-squares routines with explicit linear algebra."""

from __future__ import annotations

import numpy as np


def ols_coefficients(design: np.ndarray, target: np.ndarray) -> np.ndarray:
    """Return least-squares coefficients using a stable QR/SVD-backed solver."""
    x = np.asarray(design, dtype=float)
    y = np.asarray(target, dtype=float)
    if x.ndim != 2 or y.ndim != 1 or x.shape[0] != y.size:
        raise ValueError("design must be 2-D and have one target per row")
    if x.shape[0] < x.shape[1]:
        raise ValueError("at least as many observations as features are required")
    coefficients, _, _, _ = np.linalg.lstsq(x, y, rcond=None)
    return np.asarray(coefficients, dtype=float)


def fitted_values(design: np.ndarray, target: np.ndarray) -> np.ndarray:
    """Return in-sample fitted values from ordinary least squares."""
    x = np.asarray(design, dtype=float)
    return x @ ols_coefficients(x, target)
