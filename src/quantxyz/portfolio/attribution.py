"""Portfolio turnover and component-risk attribution."""

from __future__ import annotations

import numpy as np


def _vector(values: np.ndarray, name: str) -> np.ndarray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size == 0 or not np.isfinite(result).all():
        raise ValueError(f"{name} must be a non-empty finite vector")
    return result


def turnover(previous_weights: np.ndarray, current_weights: np.ndarray) -> float:
    """Return one-way turnover as half the L1 change in weights.

    The factor one-half avoids counting a sale and a purchase as two units when
    a fully invested portfolio is rebalanced without external cash flows.
    """
    previous = _vector(previous_weights, "previous_weights")
    current = _vector(current_weights, "current_weights")
    if previous.size != current.size:
        raise ValueError("weight vectors must have equal length")
    return float(0.5 * np.abs(current - previous).sum())


def component_risk_contributions(
    weights: np.ndarray,
    covariance: np.ndarray,
) -> np.ndarray:
    """Return signed component contributions w_i (Sigma w)_i to variance."""
    values = _vector(weights, "weights")
    matrix = np.asarray(covariance, dtype=float)
    if matrix.shape != (values.size, values.size) or not np.isfinite(matrix).all():
        raise ValueError("covariance must match weights and be finite")
    if not np.allclose(matrix, matrix.T):
        raise ValueError("covariance must be symmetric")
    return values * (matrix @ values)


def risk_contribution_fractions(
    weights: np.ndarray,
    covariance: np.ndarray,
) -> np.ndarray:
    """Return component contributions divided by total portfolio variance."""
    contributions = component_risk_contributions(weights, covariance)
    total = float(contributions.sum())
    if total <= 0.0:
        raise ValueError("portfolio variance must be positive")
    return contributions / total


def deterministic_stress_report(
    weights: np.ndarray,
    scenario_returns: np.ndarray,
    *,
    portfolio_value: float = 1.0,
) -> dict[str, float | list[float]]:
    """Evaluate a fixed set of scenario returns without fitting or randomness.

    Each row is a scenario and each column is an asset. Loss is reported as a
    positive currency amount when the stressed portfolio return is negative.
    """
    values = _vector(weights, "weights")
    scenarios = np.asarray(scenario_returns, dtype=float)
    if scenarios.ndim != 2 or scenarios.shape[1] != values.size or not np.isfinite(scenarios).all():
        raise ValueError("scenario_returns must be finite with one column per asset")
    if not np.isfinite(portfolio_value) or portfolio_value <= 0.0:
        raise ValueError("portfolio_value must be finite and positive")
    returns = scenarios @ values
    losses = np.maximum(0.0, -returns * portfolio_value)
    worst_index = int(np.argmax(losses)) if losses.size else -1
    return {
        "scenario_count": float(losses.size),
        "worst_loss": float(losses[worst_index]) if worst_index >= 0 else 0.0,
        "worst_scenario_index": float(worst_index),
        "losses": losses.tolist(),
        "portfolio_returns": returns.tolist(),
    }
