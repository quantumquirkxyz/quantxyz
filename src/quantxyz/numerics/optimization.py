"""Long-only quadratic optimization primitives."""

from __future__ import annotations

import numpy as np


def validate_simplex_weights(weights: np.ndarray, tolerance: float = 1e-10) -> None:
    """Validate non-negative weights that sum to one."""
    values = np.asarray(weights, dtype=float)
    if values.ndim != 1 or values.size == 0 or not np.isfinite(values).all():
        raise ValueError("weights must be a finite non-empty vector")
    if np.any(values < -tolerance) or not np.isclose(values.sum(), 1.0, atol=tolerance):
        raise ValueError("weights must be non-negative and sum to one")


def quadratic_objective(
    weights: np.ndarray,
    covariance: np.ndarray,
    expected_returns: np.ndarray,
    risk_aversion: float = 1.0,
) -> float:
    """Evaluate 0.5 w' Sigma w - mu' w scaled by risk aversion."""
    values = np.asarray(weights, dtype=float)
    matrix = np.asarray(covariance, dtype=float)
    returns = np.asarray(expected_returns, dtype=float)
    validate_simplex_weights(values)
    if matrix.shape != (values.size, values.size) or returns.shape != values.shape:
        raise ValueError("dimensions must match weights")
    if risk_aversion <= 0 or not np.isfinite(risk_aversion):
        raise ValueError("risk_aversion must be positive and finite")
    return float(0.5 * risk_aversion * values @ matrix @ values - returns @ values)


def _project_simplex(values: np.ndarray) -> np.ndarray:
    """Project a vector onto the non-negative unit simplex."""
    sorted_values = np.sort(values)[::-1]
    cumulative = np.cumsum(sorted_values)
    rho_candidates = np.nonzero(
        sorted_values * np.arange(1, values.size + 1) > cumulative - 1.0
    )[0]
    if rho_candidates.size == 0:
        return np.full(values.size, 1.0 / values.size)
    rho = int(rho_candidates[-1])
    threshold = (cumulative[rho] - 1.0) / (rho + 1)
    return np.maximum(values - threshold, 0.0)


def solve_long_only_quadratic_program(
    covariance: np.ndarray,
    expected_returns: np.ndarray,
    *,
    risk_aversion: float = 1.0,
    iterations: int = 2_000,
    tolerance: float = 1e-10,
) -> np.ndarray:
    """Solve a convex simplex-constrained quadratic by projected gradient."""
    matrix = np.asarray(covariance, dtype=float)
    returns = np.asarray(expected_returns, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("covariance must be square")
    if returns.ndim != 1 or returns.size != matrix.shape[0]:
        raise ValueError("expected_returns must match covariance")
    if not np.allclose(matrix, matrix.T, atol=1e-10):
        raise ValueError("covariance must be symmetric")
    if risk_aversion <= 0 or iterations <= 0:
        raise ValueError("risk_aversion and iterations must be positive")
    weights = np.full(returns.size, 1.0 / returns.size)
    lipschitz = risk_aversion * max(float(np.linalg.eigvalsh(matrix).max()), 1e-12)
    step = 1.0 / lipschitz
    for _ in range(iterations):
        gradient = risk_aversion * matrix @ weights - returns
        updated = _project_simplex(weights - step * gradient)
        if np.linalg.norm(updated - weights, ord=2) <= tolerance:
            weights = updated
            break
        weights = updated
    validate_simplex_weights(weights, tolerance=1e-8)
    return weights
