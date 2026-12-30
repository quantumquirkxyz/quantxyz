"""Implied-volatility utilities for European options."""

from __future__ import annotations

from math import exp, log, sqrt

from scipy.stats import norm

from .black_scholes import black_scholes_price


def _black_scholes_vega(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    dividend_yield: float,
) -> float:
    """Return ``dV/dsigma`` for either European option type."""
    scale = volatility * sqrt(maturity)
    d1 = (log(spot / strike) + (rate - dividend_yield + 0.5 * volatility**2) * maturity) / scale
    return spot * exp(-dividend_yield * maturity) * norm.pdf(d1) * sqrt(maturity)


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
    low_value = black_scholes_price(spot, strike, maturity, rate, lower, option, dividend_yield)
    high_value = black_scholes_price(spot, strike, maturity, rate, upper, option, dividend_yield)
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


def implied_volatility_newton(
    market_price: float,
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    option: str = "call",
    dividend_yield: float = 0.0,
    initial_volatility: float = 0.2,
    lower: float = 1e-8,
    upper: float = 5.0,
    tolerance: float = 1e-10,
    max_iterations: int = 100,
) -> float:
    """Solve implied volatility with safeguarded Newton-Raphson iterations.

    Newton's update is

    ``sigma_(n+1) = sigma_n - (BS(sigma_n) - market_price) / Vega(sigma_n)``.

    The no-arbitrage volatility bracket is retained as a safeguard: an update
    outside the bracket is replaced by its midpoint, and the bracket is updated
    after every residual evaluation. This keeps the speed of Newton's method
    without accepting an unbounded or invalid volatility iterate.
    """
    if market_price <= 0:
        raise ValueError("market_price must be positive")
    if initial_volatility <= 0 or lower <= 0 or upper <= lower:
        raise ValueError("invalid volatility initial value or bracket")
    if not lower <= initial_volatility <= upper:
        raise ValueError("initial_volatility must lie inside the bracket")

    low_value = black_scholes_price(spot, strike, maturity, rate, lower, option, dividend_yield)
    high_value = black_scholes_price(spot, strike, maturity, rate, upper, option, dividend_yield)
    if not low_value <= market_price <= high_value:
        raise ValueError("market price is outside the supported volatility bracket")

    low, high = lower, upper
    volatility = initial_volatility
    for _ in range(max_iterations):
        value = black_scholes_price(
            spot, strike, maturity, rate, volatility, option, dividend_yield
        )
        residual = value - market_price
        if abs(residual) <= tolerance:
            return volatility
        if residual < 0:
            low = volatility
        else:
            high = volatility

        vega = _black_scholes_vega(spot, strike, maturity, rate, volatility, dividend_yield)
        newton = volatility - residual / vega
        volatility = newton if low < newton < high else (low + high) / 2.0

    raise RuntimeError("Newton-Raphson implied-volatility solver did not converge")
