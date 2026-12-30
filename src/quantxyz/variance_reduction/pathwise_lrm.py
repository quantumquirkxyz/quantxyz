"""Pathwise and likelihood-ratio Monte Carlo Greeks."""

from __future__ import annotations

import numpy as np


def _terminal_prices(
    spot: float, maturity: float, rate: float, volatility: float, normals: np.ndarray
) -> np.ndarray:
    if min(spot, maturity, volatility) <= 0 or not np.isfinite(rate):
        raise ValueError("spot, maturity, and volatility must be positive")
    values = np.asarray(normals, dtype=float)
    if values.ndim != 1 or not values.size or not np.isfinite(values).all():
        raise ValueError("normals must be a non-empty finite vector")
    return spot * np.exp(
        (rate - 0.5 * volatility**2) * maturity + volatility * np.sqrt(maturity) * values
    )


def pathwise_call_delta(
    spot: float, strike: float, maturity: float, rate: float, volatility: float, normals: np.ndarray
) -> float:
    """Estimate call delta by differentiating payoff paths through ``S_T``."""
    if strike <= 0:
        raise ValueError("strike must be positive")
    terminal = _terminal_prices(spot, maturity, rate, volatility, normals)
    derivative = terminal / spot
    return float(np.exp(-rate * maturity) * np.mean((terminal > strike) * derivative))


def likelihood_ratio_call_delta(
    spot: float, strike: float, maturity: float, rate: float, volatility: float, normals: np.ndarray
) -> float:
    """Estimate call delta with the lognormal score-function derivative."""
    if strike <= 0:
        raise ValueError("strike must be positive")
    terminal = _terminal_prices(spot, maturity, rate, volatility, normals)
    payoff = np.maximum(terminal - strike, 0.0)
    score = (np.log(terminal / spot) - (rate - 0.5 * volatility**2) * maturity) / (
        spot * volatility**2 * maturity
    )
    return float(np.exp(-rate * maturity) * np.mean(payoff * score))


def estimator_variance(pathwise: np.ndarray, likelihood_ratio: np.ndarray) -> tuple[float, float]:
    """Return sample variances for two per-path Greek estimators."""
    first = np.asarray(pathwise, dtype=float)
    second = np.asarray(likelihood_ratio, dtype=float)
    if first.shape != second.shape or first.ndim != 1 or first.size < 2:
        raise ValueError("estimators must be aligned vectors with at least two paths")
    return float(np.var(first, ddof=1)), float(np.var(second, ddof=1))
