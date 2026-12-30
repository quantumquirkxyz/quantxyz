"""Garman--Kohlhagen foreign-exchange option pricing."""

from __future__ import annotations

from math import exp, log, sqrt

import numpy as np
from scipy.stats import norm


def garman_kohlhagen_price(
    spot: float,
    strike: float,
    maturity: float,
    domestic_rate: float,
    foreign_rate: float,
    volatility: float,
    option: str = "call",
) -> float:
    """Price an FX option where foreign currency is a continuous yield."""
    if min(spot, strike, maturity, volatility) <= 0 or option not in {"call", "put"}:
        raise ValueError("spot, strike, maturity, volatility must be positive")
    scale = volatility * sqrt(maturity)
    d1 = (
        log(spot / strike) + (domestic_rate - foreign_rate + 0.5 * volatility**2) * maturity
    ) / scale
    d2 = d1 - scale
    domestic = exp(-domestic_rate * maturity)
    foreign = exp(-foreign_rate * maturity)
    if option == "call":
        return float(spot * foreign * norm.cdf(d1) - strike * domestic * norm.cdf(d2))
    return float(strike * domestic * norm.cdf(-d2) - spot * foreign * norm.cdf(-d1))


def garman_kohlhagen_delta(
    spot: float,
    strike: float,
    maturity: float,
    domestic_rate: float,
    foreign_rate: float,
    volatility: float,
    option: str = "call",
) -> float:
    """Return the spot delta in domestic-currency units per FX unit."""
    if min(spot, strike, maturity, volatility) <= 0 or option not in {"call", "put"}:
        raise ValueError("spot, strike, maturity, volatility must be positive")
    d1 = (log(spot / strike) + (domestic_rate - foreign_rate + 0.5 * volatility**2) * maturity) / (
        volatility * sqrt(maturity)
    )
    factor = exp(-foreign_rate * maturity)
    return float(factor * norm.cdf(d1) if option == "call" else factor * (norm.cdf(d1) - 1.0))


def fx_put_call_parity(
    spot: float, maturity: float, domestic_rate: float, foreign_rate: float, strike: float
) -> float:
    """Return the parity right-hand side ``S e^-rfT - K e^-rdT``."""
    if min(spot, maturity, strike) <= 0 or not np.isfinite(domestic_rate + foreign_rate):
        raise ValueError("spot, maturity, and strike must be positive")
    return float(spot * exp(-foreign_rate * maturity) - strike * exp(-domestic_rate * maturity))
