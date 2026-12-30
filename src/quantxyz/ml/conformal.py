"""Split conformal prediction for point forecasts."""

from __future__ import annotations

import numpy as np


def absolute_residual_scores(y_true: np.ndarray, y_pred: np.ndarray) -> np.ndarray:
    """Return nonconformity scores for a calibration sample."""
    actual = np.asarray(y_true, dtype=float)
    predicted = np.asarray(y_pred, dtype=float)
    if actual.ndim != 1 or actual.shape != predicted.shape:
        raise ValueError("y_true and y_pred must be one-dimensional with equal shape")
    return np.abs(actual - predicted)


def conformal_quantile(scores: np.ndarray, alpha: float = 0.1) -> float:
    """Return the finite-sample split-conformal quantile."""
    values = np.sort(np.asarray(scores, dtype=float))
    if values.ndim != 1 or values.size == 0 or not 0.0 < alpha < 1.0:
        raise ValueError("scores must be non-empty and alpha must lie in (0, 1)")
    index = min(values.size - 1, int(np.ceil((values.size + 1) * (1.0 - alpha))) - 1)
    return float(values[index])


def prediction_interval(
    point_forecast: np.ndarray, calibration_scores: np.ndarray, alpha: float = 0.1
) -> tuple[np.ndarray, np.ndarray]:
    """Construct marginal split-conformal intervals around point forecasts."""
    forecast = np.asarray(point_forecast, dtype=float)
    if forecast.ndim != 1 or not np.isfinite(forecast).all():
        raise ValueError("point_forecast must be a finite vector")
    radius = conformal_quantile(calibration_scores, alpha)
    return forecast - radius, forecast + radius


def empirical_coverage(y_true: np.ndarray, lower: np.ndarray, upper: np.ndarray) -> float:
    """Measure interval coverage on a held-out sample."""
    actual = np.asarray(y_true, dtype=float)
    lo = np.asarray(lower, dtype=float)
    hi = np.asarray(upper, dtype=float)
    if actual.ndim != 1 or actual.shape != lo.shape or lo.shape != hi.shape:
        raise ValueError("all interval arrays must be one-dimensional and equal")
    if np.any(lo > hi):
        raise ValueError("lower bounds cannot exceed upper bounds")
    return float(np.mean((actual >= lo) & (actual <= hi)))
