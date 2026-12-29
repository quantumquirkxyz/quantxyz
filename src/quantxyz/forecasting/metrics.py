"""Metrics and chronological evaluation helpers for forecasting studies."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
import pandas as pd


def _vector(values: Sequence[float] | np.ndarray, name: str) -> np.ndarray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size == 0 or not np.isfinite(result).all():
        raise ValueError(f"{name} must be a non-empty finite vector")
    return result


def mean_squared_error(
    actual: Sequence[float] | np.ndarray,
    predicted: Sequence[float] | np.ndarray,
) -> float:
    """Return the sample mean of squared forecast errors."""
    y_true = _vector(actual, "actual")
    y_pred = _vector(predicted, "predicted")
    if y_true.shape != y_pred.shape:
        raise ValueError("actual and predicted must have the same shape")
    return float(np.mean((y_true - y_pred) ** 2))


def mean_absolute_error(
    actual: Sequence[float] | np.ndarray,
    predicted: Sequence[float] | np.ndarray,
) -> float:
    """Return the sample mean of absolute forecast errors."""
    y_true = _vector(actual, "actual")
    y_pred = _vector(predicted, "predicted")
    if y_true.shape != y_pred.shape:
        raise ValueError("actual and predicted must have the same shape")
    return float(np.mean(np.abs(y_true - y_pred)))


def directional_accuracy(
    actual: Sequence[float] | np.ndarray,
    predicted: Sequence[float] | np.ndarray,
) -> float:
    """Return the fraction of matching signs, including zero as a sign."""
    y_true = _vector(actual, "actual")
    y_pred = _vector(predicted, "predicted")
    if y_true.shape != y_pred.shape:
        raise ValueError("actual and predicted must have the same shape")
    return float(np.mean(np.sign(y_true) == np.sign(y_pred)))


def evaluate_predictions(
    actual: Sequence[float] | np.ndarray,
    predicted: Sequence[float] | np.ndarray,
) -> dict[str, float]:
    """Compute descriptive forecast metrics without implying economic performance."""
    return {
        "mse": mean_squared_error(actual, predicted),
        "mae": mean_absolute_error(actual, predicted),
        "directional_accuracy": directional_accuracy(actual, predicted),
    }


def chronological_evaluate(
    model: object,
    features: np.ndarray | None,
    targets: Sequence[float] | np.ndarray,
    timestamps: Sequence[object] | np.ndarray,
    *,
    train_fraction: float = 0.7,
) -> dict[str, float | int | str]:
    """Fit once on the prefix and evaluate once on the chronological suffix.

    The model must expose fit/predict. If features is None, the model is treated
    as a univariate baseline whose fit accepts targets and whose predict accepts
    an observation count. Otherwise fit accepts features and targets and predict
    accepts a feature matrix. No shuffling, refitting on test data, or future
    feature transformation is performed.
    """
    y_values = _vector(targets, "targets")
    x_values = None if features is None else np.asarray(features, dtype=float)
    if x_values is not None:
        if x_values.ndim != 2 or x_values.shape[0] != y_values.size:
            raise ValueError("features must have one row per target")
        if not np.isfinite(x_values).all():
            raise ValueError("features must be finite")
    time_values = pd.to_datetime(np.asarray(timestamps), utc=True)
    if time_values.ndim != 1 or time_values.size != y_values.size:
        raise ValueError("timestamps must have one value per target")
    if time_values.isna().any() or time_values.duplicated().any():
        raise ValueError("timestamps must be non-null and unique")
    if not time_values.is_monotonic_increasing:
        raise ValueError("timestamps must be sorted in ascending order")
    if not 0.0 < train_fraction < 1.0:
        raise ValueError("train_fraction must lie strictly between zero and one")
    split = int(y_values.size * train_fraction)
    if split < 1 or split >= y_values.size:
        raise ValueError("train_fraction must leave non-empty train and test sets")
    fit = getattr(model, "fit", None)
    predict = getattr(model, "predict", None)
    if not callable(fit) or not callable(predict):
        raise TypeError("model must expose callable fit and predict methods")
    if x_values is None:
        fit(y_values[:split])
        predictions = predict(y_values.size - split)
    else:
        fit(x_values[:split], y_values[:split])
        predictions = predict(x_values[split:])
    scores = evaluate_predictions(y_values[split:], predictions)
    return {
        **scores,
        "train_size": split,
        "test_size": y_values.size - split,
        "test_start": time_values.iloc[split].isoformat(),
        "model": type(model).__name__,
    }
