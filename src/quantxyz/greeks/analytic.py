"""Closed-form Black-Scholes-Merton Greeks."""

from __future__ import annotations

from dataclasses import dataclass
from math import exp, pi, sqrt

from scipy.stats import norm

from quantxyz.pricing.black_scholes import black_scholes_d1_d2


@dataclass(frozen=True, slots=True)
class BlackScholesGreeks:
    delta: float
    gamma: float
    vega: float
    theta: float
    rho: float


def black_scholes_greeks(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> BlackScholesGreeks:
    """Return BSM Greeks using the desk convention ``Theta = dV/dt``.

    Here ``t`` is calendar time with maturity held fixed.  Consequently the
    reported theta is the negative of the derivative with respect to increasing
    time-to-maturity.
    """
    if option not in {"call", "put"}:
        raise ValueError("option must be 'call' or 'put'")
    d1, d2 = black_scholes_d1_d2(spot, strike, maturity, rate, volatility, dividend_yield)
    root_t = sqrt(maturity)
    sd = exp(-dividend_yield * maturity)
    kd = exp(-rate * maturity)
    density = exp(-0.5 * d1**2) / sqrt(2.0 * pi)
    gamma = sd * density / (spot * volatility * root_t)
    vega = spot * sd * density * root_t
    if option == "call":
        delta = sd * norm.cdf(d1)
        theta = (
            -spot * sd * density * volatility / (2 * root_t)
            - rate * strike * kd * norm.cdf(d2)
            + dividend_yield * spot * sd * norm.cdf(d1)
        )
        rho = strike * maturity * kd * norm.cdf(d2)
    else:
        delta = sd * (norm.cdf(d1) - 1.0)
        theta = (
            -spot * sd * density * volatility / (2 * root_t)
            + rate * strike * kd * norm.cdf(-d2)
            - dividend_yield * spot * sd * norm.cdf(-d1)
        )
        rho = -strike * maturity * kd * norm.cdf(-d2)
    return BlackScholesGreeks(delta, gamma, vega, theta, rho)
