"""Implied-volatility utilities for European options."""

from __future__ import annotations

from .black_scholes import black_scholes_price


def implied_volatility(
    market_price: float,
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    option: str = "call",
    dividend_yield: float = 0.0,
    lower: float = 1e-8,
    upper: float = 5.0,
    tolerance: float = 1e-10,
    max_iterations: int = 200,
) -> float:
    """Solve for volatility by bisection under Black-Scholes assumptions."""
    if market_price <= 0:
        raise ValueError("market_price must be positive")
    if lower <= 0 or upper <= lower:
        raise ValueError("invalid volatility bracket")
    low_value = black_scholes_price(
        spot, strike, maturity, rate, lower, option, dividend_yield
    )
    high_value = black_scholes_price(
        spot, strike, maturity, rate, upper, option, dividend_yield
    )
    if not low_value <= market_price <= high_value:
        raise ValueError("market price is outside the supported volatility bracket")

    low, high = lower, upper
    for _ in range(max_iterations):
        mid = (low + high) / 2.0
        value = black_scholes_price(spot, strike, maturity, rate, mid, option, dividend_yield)
        if abs(value - market_price) <= tolerance:
            return mid
        if value < market_price:
            low = mid
        else:
            high = mid
    raise RuntimeError("implied-volatility solver did not converge")
