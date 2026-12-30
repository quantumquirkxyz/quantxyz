"""Simple residual-based cointegration diagnostics."""

from __future__ import annotations

import numpy as np


def ols_slope(x: np.ndarray, y: np.ndarray) -> float:
    """Return the no-intercept slope ``beta=(x'y)/(x'x)``."""
    x_array = np.asarray(x, dtype=float)
    y_array = np.asarray(y, dtype=float)
    if x_array.ndim != 1 or y_array.ndim != 1 or x_array.size != y_array.size or x_array.size == 0:
        raise ValueError("x and y must be non-empty one-dimensional arrays of equal length")
    denominator = float(x_array @ x_array)
    if denominator == 0:
        raise ValueError("x must have non-zero variation")
    return float(x_array @ y_array / denominator)


def hedge_residual(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Return ``y-beta*x`` using the deterministic no-intercept hedge ratio."""
    beta = ols_slope(x, y)
    return np.asarray(y, dtype=float) - beta * np.asarray(x, dtype=float)


def half_life_ar1(values: np.ndarray) -> float:
    """Estimate mean-reversion half-life from ``z_t = a + phi z_(t-1)``."""
    series = np.asarray(values, dtype=float)
    if series.ndim != 1 or series.size < 3:
        raise ValueError("values must contain at least three observations")
    x = series[:-1]
    y = series[1:]
    phi = ols_slope(x, y)
    if not 0 < phi < 1:
        raise ValueError("estimated AR coefficient must lie in (0, 1)")
    return float(-np.log(2.0) / np.log(phi))
