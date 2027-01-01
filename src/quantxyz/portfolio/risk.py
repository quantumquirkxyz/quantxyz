"""Historical and scenario risk metrics for research portfolios."""

from __future__ import annotations

import numpy as np


def _returns(values: np.ndarray) -> np.ndarray:
    result = np.asarray(values, dtype=float)
    if result.ndim != 1 or result.size == 0 or not np.isfinite(result).all():
        raise ValueError("returns must be a non-empty finite vector")
    return result


def historical_var(returns: np.ndarray, *, confidence: float = 0.95) -> float:
    """Return empirical VaR as a non-negative loss quantile.

    Returns are expressed in PnL units. Losses are ``max(-return, 0)`` and
    VaR is the linear-interpolated ``confidence`` quantile of that loss sample.
    """
    if not np.isfinite(confidence) or not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between zero and one")
    losses = np.maximum(-_returns(returns), 0.0)
    return float(np.quantile(losses, confidence, method="linear"))


def expected_shortfall(returns: np.ndarray, *, confidence: float = 0.95) -> float:
    """Return finite-sample tail mean with fractional boundary mass."""
    if not np.isfinite(confidence) or not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between zero and one")
    losses = np.sort(np.maximum(-_returns(returns), 0.0))[::-1]
    tail_mass = losses.size * (1.0 - confidence)
    whole = int(np.floor(tail_mass))
    fraction = tail_mass - whole
    weighted_sum = float(losses[:whole].sum())
    if fraction > 0.0 and whole < losses.size:
        weighted_sum += fraction * float(losses[whole])
    return float(weighted_sum / tail_mass)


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
