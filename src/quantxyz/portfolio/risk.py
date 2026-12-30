"""Historical and scenario risk metrics for research portfolios."""

from __future__ import annotations

import numpy as np


def _returns(values: np.ndarray) -> np.ndarray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size == 0 or not np.isfinite(result).all():
        raise ValueError("returns must be a non-empty finite vector")
    return result


def historical_var(returns: np.ndarray, *, confidence: float = 0.95) -> float:
    """Return positive loss-at-risk from a historical return sample."""
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between zero and one")
    return float(max(0.0, -np.quantile(_returns(returns), 1.0 - confidence)))


def expected_shortfall(returns: np.ndarray, *, confidence: float = 0.95) -> float:
    """Return average loss conditional on returns below the VaR quantile."""
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between zero and one")
    values = _returns(returns)
    cutoff = np.quantile(values, 1.0 - confidence)
    tail = values[values <= cutoff]
    return float(max(0.0, -tail.mean()))


def max_drawdown(equity: np.ndarray) -> float:
    """Return maximum peak-to-trough loss as a non-negative fraction."""
    values = _returns(equity)
    if np.any(values <= 0):
        raise ValueError("equity values must be strictly positive")
    peaks = np.maximum.accumulate(values)
    return float(np.max((peaks - values) / peaks))


def stress_loss(returns: np.ndarray, shock: float) -> float:
    """Return aggregate loss under an additive return shock."""
    if not np.isfinite(shock):
        raise ValueError("shock must be finite")
    stressed = _returns(returns) + shock
    return float(max(0.0, -stressed.sum()))
