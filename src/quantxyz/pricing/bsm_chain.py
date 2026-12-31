"""Executable identities connecting GBM, risk-neutral pricing, and BSM PDE."""

from __future__ import annotations

from .black_scholes import black_scholes_price


def log_gbm_drift(mu: float, volatility: float) -> float:
    """Return the drift of ``log(S)`` under physical GBM dynamics."""
    if volatility < 0:
        raise ValueError("volatility must be non-negative")
    return mu - 0.5 * volatility**2


def risk_neutral_log_drift(rate: float, dividend_yield: float, volatility: float) -> float:
    """Return the log-price drift after the risk-neutral measure change."""
    return log_gbm_drift(rate - dividend_yield, volatility)


def discounted_forward_expectation(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> float:
    """Return the BSM price as the discounted risk-neutral payoff expectation.

    The closed form is used as a verified reference for Monte Carlo or PDE
    implementations; it is not an independent proof of the pricing theorem.
    """
    return black_scholes_price(spot, strike, maturity, rate, volatility, option, dividend_yield)


def bsm_pde_residual(
    value: float,
    time_derivative: float,
    spot_derivative: float,
    gamma: float,
    spot: float,
    rate: float,
    volatility: float,
    dividend_yield: float = 0.0,
) -> float:
    """Evaluate the residual of the BSM PDE at a point.

    A sufficiently accurate solution satisfies
    ``V_t + (r-q)S V_S + .5 sigma² S² V_SS - rV = 0``.
    """
    return (
        time_derivative
        + (rate - dividend_yield) * spot * spot_derivative
        + 0.5 * volatility**2 * spot**2 * gamma
        - rate * value
    )
