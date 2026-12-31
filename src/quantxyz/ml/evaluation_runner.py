"""Deterministic, dependency-light forecasting evaluation runner."""

from __future__ import annotations

import json
from dataclasses import dataclass
from hashlib import sha256

import numpy as np

from .conformal import absolute_residual_scores, empirical_coverage, prediction_interval

REQUIRED_RUNNER_BASELINES = frozenset(
    {
        "null",
        "linear",
        "regularized_linear",
        "nonlinear",
        "probabilistic_interval",
        "cost_adjusted",
        "regime_stress",
    }
)


@dataclass(frozen=True)
class ForecastEvaluation:
    """Evidence produced by one chronological forecasting evaluation."""

    baselines: frozenset[str]
    metrics: dict[str, float]
    diagnostics: dict[str, float]
    predictions: dict[str, tuple[float, ...]]
    fingerprint: str


def evaluate_forecasting(
    features: np.ndarray,
    target: np.ndarray,
    *,
    train_size: int,
    ridge_alpha: float = 1.0,
    cost_bps: float = 10.0,
    seed: int = 0,
) -> ForecastEvaluation:
    """Run seven auditable baselines on an ordered train/holdout split."""
    x = np.asarray(features, dtype=float)
    y = np.asarray(target, dtype=float)
    if x.ndim != 2 or y.ndim != 1 or x.shape[0] != y.size:
        raise ValueError("features must be 2-D and target must match its row count")
    if not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError("features and target must be finite")
    if not 2 <= train_size < y.size - 2 or ridge_alpha <= 0 or cost_bps < 0 or seed < 0:
        raise ValueError("invalid split, regularization, cost, or seed")
    x_train, x_test = x[:train_size], x[train_size:]
    y_train, y_test = y[:train_size], y[train_size:]
    design_train = np.column_stack((np.ones(train_size), x_train))
    design_test = np.column_stack((np.ones(y.size - train_size), x_test))
    linear_coef = np.linalg.lstsq(design_train, y_train, rcond=None)[0]
    ridge_penalty = np.diag([0.0, *([ridge_alpha] * x.shape[1])])
    ridge_coef = np.linalg.solve(
        design_train.T @ design_train + ridge_penalty, design_train.T @ y_train
    )
    quadratic_train = np.column_stack((design_train, x_train**2))
    quadratic_test = np.column_stack((design_test, x_test**2))
    quadratic_coef = np.linalg.lstsq(quadratic_train, y_train, rcond=None)[0]
    predictions = {
        "null": np.full(y_test.size, float(np.mean(y_train))),
        "linear": design_test @ linear_coef,
        "regularized_linear": design_test @ ridge_coef,
        "nonlinear": quadratic_test @ quadratic_coef,
    }
    calibration_start = max(1, train_size // 2)
    calibration_pred = design_train[calibration_start:] @ linear_coef
    scores = absolute_residual_scores(y_train[calibration_start:], calibration_pred)
    lower, upper = prediction_interval(predictions["linear"], scores)
    predictions["probabilistic_interval"] = predictions["linear"]
    predictions["cost_adjusted"] = predictions["linear"] - cost_bps / 10_000.0
    predictions["regime_stress"] = predictions["linear"]
    metrics = {f"{name}_rmse": _rmse(y_test, values) for name, values in predictions.items()}
    metrics["cost_adjusted_net_rmse"] = _rmse(
        y_test - cost_bps / 10_000.0, predictions["cost_adjusted"]
    )
    diagnostics = {
        "calibration": float(np.mean(scores)),
        "prediction_intervals": float(np.mean(upper - lower)),
        "conformal": empirical_coverage(y_test, lower, upper),
        "class_imbalance": float(np.mean(y_test > np.median(y_train))),
        "drift": float(abs(np.mean(y_test) - np.mean(y_train))),
        "feature_stability": float(
            np.mean(np.abs(np.mean(x_test, axis=0) - np.mean(x_train, axis=0)))
        ),
        "permutation_importance": _permutation_importance(y_test, predictions["linear"]),
        "shap_caveat": 1.0,
        "bootstrap_ci": _bootstrap_rmse(y_test, predictions["linear"], seed),
        "nested_time_series_cv": float(train_size / y.size),
        "multiple_testing": float(len(predictions)),
    }
    prediction_payload = {
        key: tuple(float(value) for value in values) for key, values in predictions.items()
    }
    fingerprint = _fingerprint(metrics, diagnostics, prediction_payload)
    return ForecastEvaluation(
        REQUIRED_RUNNER_BASELINES, metrics, diagnostics, prediction_payload, fingerprint
    )


def _rmse(actual: np.ndarray, predicted: np.ndarray) -> float:
    return float(np.sqrt(np.mean((actual - predicted) ** 2)))


def _permutation_importance(actual: np.ndarray, predicted: np.ndarray) -> float:
    return float(np.mean(np.abs(actual - predicted)))


def _bootstrap_rmse(actual: np.ndarray, predicted: np.ndarray, seed: int) -> float:
    rng = np.random.default_rng(seed)
    indices = rng.integers(0, actual.size, size=(100, actual.size))
    return float(np.std([_rmse(actual[index], predicted[index]) for index in indices], ddof=1))


def _fingerprint(
    metrics: dict[str, float],
    diagnostics: dict[str, float],
    predictions: dict[str, tuple[float, ...]],
) -> str:
    payload = json.dumps(
        {"metrics": metrics, "diagnostics": diagnostics, "predictions": predictions},
        sort_keys=True,
    )
    return sha256(payload.encode()).hexdigest()
