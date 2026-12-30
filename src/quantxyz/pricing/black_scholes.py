"""Black-Scholes-Merton analytical pricing.

Assumptions: frictionless market, constant continuously compounded rate,
constant volatility, lognormal underlying, European exercise, and no
dividends unless a continuous dividend yield is supplied.
"""

from __future__ import annotations

from math import exp, log, sqrt

from scipy.stats import norm


def black_scholes_d1_d2(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    dividend_yield: float = 0.0,
) -> tuple[float, float]:
    """Return the BSM d1 and d2 terms for positive maturity and volatility."""
    if spot <= 0 or strike <= 0 or maturity <= 0 or volatility <= 0:
        raise ValueError("spot, strike, maturity, and volatility must be positive")
    scale = volatility * sqrt(maturity)
    d1 = (log(spot / strike) + (rate - dividend_yield + 0.5 * volatility**2) * maturity) / scale
    return d1, d1 - scale


def _validate_inputs(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    dividend_yield: float,
) -> None:
    if spot <= 0 or strike <= 0:
        raise ValueError("spot and strike must be positive")
    if maturity < 0:
        raise ValueError("maturity must be non-negative")
    if volatility < 0:
        raise ValueError("volatility must be non-negative")


def black_scholes_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> float:
    """Return the no-arbitrage European call or put value."""
    _validate_inputs(spot, strike, maturity, rate, volatility, dividend_yield)
    if option not in {"call", "put"}:
        raise ValueError("option must be 'call' or 'put'")

    discounted_spot = spot * exp(-dividend_yield * maturity)
    discounted_strike = strike * exp(-rate * maturity)

    if maturity == 0 or volatility == 0:
        intrinsic = max(spot - strike, 0.0) if option == "call" else max(strike - spot, 0.0)
        return (
            intrinsic
            if maturity == 0
            else max(discounted_spot - discounted_strike, 0.0)
            if option == "call"
            else max(discounted_strike - discounted_spot, 0.0)
        )

    sigma_sqrt_t = volatility * sqrt(maturity)
    d1 = (
        log(spot / strike) + (rate - dividend_yield + 0.5 * volatility**2) * maturity
    ) / sigma_sqrt_t
    d2 = d1 - sigma_sqrt_t

    if option == "call":
        return discounted_spot * norm.cdf(d1) - discounted_strike * norm.cdf(d2)
    return discounted_strike * norm.cdf(-d2) - discounted_spot * norm.cdf(-d1)


def black_scholes_delta(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> float:
    """Return the spot delta of a European call or put."""
    _validate_inputs(spot, strike, maturity, rate, volatility, dividend_yield)
    if option not in {"call", "put"}:
        raise ValueError("option must be 'call' or 'put'")
    if maturity == 0 or volatility == 0:
        if option == "call":
            return exp(-dividend_yield * maturity) if spot > strike else 0.0
        return -exp(-dividend_yield * maturity) if spot < strike else 0.0

    d1 = (log(spot / strike) + (rate - dividend_yield + 0.5 * volatility**2) * maturity) / (
        volatility * sqrt(maturity)
    )
    return (
        exp(-dividend_yield * maturity) * norm.cdf(d1)
        if option == "call"
        else exp(-dividend_yield * maturity) * (norm.cdf(d1) - 1.0)
    )
