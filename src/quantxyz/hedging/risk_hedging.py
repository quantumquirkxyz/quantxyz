"""Small, deterministic risk-aware hedging policy primitives."""

from __future__ import annotations

import numpy as np


def entropic_risk(losses: np.ndarray, risk_aversion: float) -> float:
    """Estimate entropic risk, using a stable log-sum-exp computation."""
    values = np.asarray(losses, dtype=float)
    if values.ndim != 1 or values.size == 0 or risk_aversion <= 0.0:
        raise ValueError("losses must be non-empty and risk_aversion must be positive")
    scaled = risk_aversion * values
    maximum = float(np.max(scaled))
    return float((maximum + np.log(np.mean(np.exp(scaled - maximum)))) / risk_aversion)


def cvar(losses: np.ndarray, level: float = 0.95) -> float:
    """Return empirical expected loss in the upper tail."""
    values = np.sort(np.asarray(losses, dtype=float))
    if values.ndim != 1 or values.size == 0 or not 0.0 < level < 1.0:
        raise ValueError("losses must be non-empty and level must lie in (0, 1)")
    cutoff = int(np.ceil(level * values.size))
    return float(values[cutoff:].mean() if cutoff < values.size else values[-1])


def linear_hedging_policy(
    features: np.ndarray, weights: np.ndarray, clip: float = 1.0
) -> np.ndarray:
    """Map features to hedge ratios with a bounded linear policy."""
    x = np.asarray(features, dtype=float)
    w = np.asarray(weights, dtype=float)
    if x.ndim != 2 or w.ndim != 1 or x.shape[1] != w.size or clip <= 0.0:
        raise ValueError("features, weights, and clip have incompatible shapes")
    return np.clip(x @ w, -clip, clip)


def hedging_error(
    option_change: np.ndarray,
    hedge_ratio: np.ndarray,
    underlying_change: np.ndarray,
    transaction_cost: float = 0.0,
) -> np.ndarray:
    """Return discrete P&L error after proportional transaction costs."""
    option = np.asarray(option_change, dtype=float)
    hedge = np.asarray(hedge_ratio, dtype=float)
    underlying = np.asarray(underlying_change, dtype=float)
    if option.shape != hedge.shape or hedge.shape != underlying.shape or transaction_cost < 0.0:
        raise ValueError("inputs must have identical shapes and non-negative costs")
    turnover = np.abs(np.diff(np.concatenate(([0.0], hedge))))
    return option - hedge * underlying - transaction_cost * turnover
