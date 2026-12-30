"""Small diagnostics for constant market-price-of-risk models."""

from __future__ import annotations

from math import exp


def market_price_of_risk(physical_drift: float, short_rate: float, volatility: float) -> float:
    """Return ``(mu-r)/sigma`` for a nonzero constant volatility."""
    if volatility <= 0.0:
        raise ValueError("volatility must be positive")
    return (physical_drift - short_rate) / volatility


def constant_density(terminal_brownian: float, horizon: float, risk_price: float) -> float:
    """Evaluate the constant-parameter Girsanov density at one terminal shock."""
    if horizon < 0.0:
        raise ValueError("horizon must be non-negative")
    return exp(-risk_price * terminal_brownian - 0.5 * risk_price**2 * horizon)
