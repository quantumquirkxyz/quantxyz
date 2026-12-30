"""Higher-order Black--Scholes sensitivities used in volatility analysis."""

from __future__ import annotations

from math import exp, log, pi, sqrt


def _d1(spot: float, strike: float, maturity: float, rate: float, volatility: float) -> float:
    return (log(spot / strike) + (rate + 0.5 * volatility**2) * maturity) / (
        volatility * sqrt(maturity)
    )


def black_scholes_vanna_volga(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
) -> tuple[float, float]:
    """Return vanna ``dDelta/dsigma`` and volga ``dVega/dsigma`` for a call.

    The formulas assume zero dividend yield.  Vega is expressed per unit
    volatility, so volga has price units per volatility squared.
    """
    if min(spot, strike, maturity, volatility) <= 0:
        raise ValueError("spot, strike, maturity, and volatility must be positive")
    d1 = _d1(spot, strike, maturity, rate, volatility)
    d2 = d1 - volatility * sqrt(maturity)
    density = exp(-0.5 * d1**2) / sqrt(2.0 * pi)
    vega = spot * density * sqrt(maturity)
    vanna = -density * d2 / volatility
    volga = vega * d1 * d2 / volatility
    return vanna, volga
