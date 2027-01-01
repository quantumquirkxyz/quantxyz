"""Portfolio risk metrics with explicit conventions."""

from __future__ import annotations

import numpy as np


def risk_contributions(weights: np.ndarray, covariance: np.ndarray) -> np.ndarray:
    """Return each asset's contribution to portfolio volatility."""
    w = np.asarray(weights, dtype=float)
    sigma = np.asarray(covariance, dtype=float)
    if w.ndim != 1 or w.size == 0 or sigma.shape != (w.size, w.size):
        raise ValueError("weights and covariance dimensions do not agree")
    if not np.isfinite(w).all() or not np.isfinite(sigma).all():
        raise ValueError("weights and covariance must be finite")
    if not np.allclose(sigma, sigma.T, atol=1e-12):
        raise ValueError("covariance must be symmetric")
    variance = float(w @ sigma @ w)
    if variance <= 0:
        raise ValueError("portfolio variance must be positive")
    marginal = sigma @ w
    return w * marginal / np.sqrt(variance)


def annualized_sharpe(mean_return: float, volatility: float, periods: int = 252) -> float:
    """Annualize a per-period arithmetic Sharpe ratio."""
    if (
        not np.isfinite(mean_return)
        or not np.isfinite(volatility)
        or volatility <= 0
        or periods <= 0
    ):
        raise ValueError("volatility and periods must be positive")
    return float(mean_return / volatility * np.sqrt(periods))
