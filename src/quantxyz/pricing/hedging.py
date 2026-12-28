"""One-step delta-hedging diagnostics under Black-Scholes assumptions."""

from __future__ import annotations

from math import exp

from .black_scholes import black_scholes_delta, black_scholes_price


def one_step_delta_hedge_pnl(
    spot_initial: float,
    spot_final: float,
    strike: float,
    maturity: float,
    dt: float,
    rate: float,
    volatility: float,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> float:
    """Return the P&L of a delta-hedged short option over one step."""
    if dt <= 0 or dt >= maturity:
        raise ValueError("dt must be positive and smaller than maturity")
    initial_value = black_scholes_price(
        spot_initial, strike, maturity, rate, volatility, option, dividend_yield
    )
    delta = black_scholes_delta(
        spot_initial, strike, maturity, rate, volatility, option, dividend_yield
    )
    remaining = maturity - dt
    final_value = black_scholes_price(
        spot_final, strike, remaining, rate, volatility, option, dividend_yield
    )
    cash = initial_value - delta * spot_initial
    return cash * exp(rate * dt) + delta * spot_final - final_value
