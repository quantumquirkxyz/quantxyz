"""Transparent time-series transformations used in the econometrics notes."""

from __future__ import annotations

import numpy as np


def first_difference(values: np.ndarray) -> np.ndarray:
    """Compute x_t - x_{t-1} without reordering observations."""
    series = np.asarray(values, dtype=float)
    if series.ndim != 1 or series.size < 2:
        raise ValueError("values must contain at least two ordered observations")
    return np.diff(series)


def ar1_forecast(last_value: float, coefficient: float, intercept: float = 0.0) -> float:
    """Return E[X_(t+1)|X_t] for an AR(1) model."""
    if abs(coefficient) >= 1:
        raise ValueError("coefficient must lie inside the stationary interval")
    return float(intercept + coefficient * last_value)
