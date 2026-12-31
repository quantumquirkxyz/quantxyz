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
    dividend_cashflow = delta * spot_initial * (exp(dividend_yield * dt) - 1.0)
    return cash * exp(rate * dt) + dividend_cashflow + delta * spot_final - final_value


def hedge_pnl_attribution(
    spot_initial: float,
    spot_final: float,
    strike: float,
    maturity: float,
    dt: float,
    rate: float,
    volatility: float,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> dict[str, float]:
    """Decompose one-step hedge P&L into delta, gamma, theta, and residual."""
    value = black_scholes_price(
        spot_initial, strike, maturity, rate, volatility, option, dividend_yield
    )
    delta = black_scholes_delta(
        spot_initial, strike, maturity, rate, volatility, option, dividend_yield
    )
    bump = max(spot_initial * 1e-4, 1e-6)
    up = black_scholes_price(
        spot_initial + bump, strike, maturity, rate, volatility, option, dividend_yield
    )
    down = black_scholes_price(
        spot_initial - bump, strike, maturity, rate, volatility, option, dividend_yield
    )
    gamma = (up - 2.0 * value + down) / bump**2
    next_value = black_scholes_price(
        spot_initial, strike, maturity - dt, rate, volatility, option, dividend_yield
    )
    theta = next_value - value
    move = spot_final - spot_initial
    delta_component = delta * move
    gamma_component = 0.5 * gamma * move**2
    total = (
        black_scholes_price(
            spot_final, strike, maturity - dt, rate, volatility, option, dividend_yield
        )
        - value
    )
    return {
        "total": total,
        "delta": delta_component,
        "gamma": gamma_component,
        "theta": theta,
        "residual": total - delta_component - gamma_component - theta,
    }
