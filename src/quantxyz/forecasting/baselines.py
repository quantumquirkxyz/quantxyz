"""Deterministic forecasting baselines for synthetic time-series studies."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def _as_vector(values: np.ndarray | list[float]) -> FloatArray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size == 0:
        raise ValueError("values must be a non-empty one-dimensional array")
    if not np.isfinite(result).all():
        raise ValueError("values must be finite")
    return result


def _as_matrix(values: np.ndarray | list[list[float]]) -> FloatArray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 2 or result.shape[0] == 0 or result.shape[1] == 0:
        raise ValueError("features must be a non-empty two-dimensional array")
    if not np.isfinite(result).all():
        raise ValueError("features must be finite")
    return result


@dataclass
class LastValueBaseline:
    """Predict every future value with the last training observation."""

    value_: float | None = None

    def fit(self, y: np.ndarray | list[float]) -> "LastValueBaseline":
        values = _as_vector(y)
        self.value_ = float(values[-1])
        return self

    def predict(self, n_observations: int) -> FloatArray:
        if self.value_ is None:
            raise RuntimeError("fit must be called before predict")
        if n_observations <= 0:
            raise ValueError("n_observations must be positive")
        return np.full(n_observations, self.value_, dtype=float)


@dataclass
class LinearRegressionBaseline:
    """Ordinary least squares baseline with an explicit intercept.

    The solver uses a least-squares decomposition rather than a matrix inverse.
    This is deterministic and remains defined for collinear synthetic features.
    """

    coefficients_: FloatArray | None = None
    intercept_: float | None = None

    def fit(
        self,
        features: np.ndarray | list[list[float]],
        targets: np.ndarray | list[float],
    ) -> "LinearRegressionBaseline":
        x_values = _as_matrix(features)
        y_values = _as_vector(targets)
        if x_values.shape[0] != y_values.size:
            raise ValueError("features and targets must have the same number of rows")
        design = np.column_stack((np.ones(x_values.shape[0]), x_values))
        solution, _, _, _ = np.linalg.lstsq(design, y_values, rcond=None)
        self.intercept_ = float(solution[0])
        self.coefficients_ = np.asarray(solution[1:], dtype=float)
        return self

    def predict(self, features: np.ndarray | list[list[float]]) -> FloatArray:
        if self.coefficients_ is None or self.intercept_ is None:
            raise RuntimeError("fit must be called before predict")
        x_values = _as_matrix(features)
        if x_values.shape[1] != self.coefficients_.size:
            raise ValueError("feature count does not match fitted model")
        return self.intercept_ + x_values @ self.coefficients_
