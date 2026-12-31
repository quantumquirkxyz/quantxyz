"""Risk-neutral Monte Carlo and cross-model derivative consistency checks."""

from __future__ import annotations

from math import exp, sqrt

import numpy as np

from .black_scholes import black_scholes_price


def risk_neutral_monte_carlo_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    *,
    option: str = "call",
    dividend_yield: float = 0.0,
    paths: int = 100_000,
    seed: int = 7,
) -> tuple[float, float]:
    """Return a discounted risk-neutral Monte Carlo price and standard error."""
    if paths < 100 or seed < 0:
        raise ValueError("paths must be at least 100 and seed must be non-negative")
    if maturity <= 0 or volatility <= 0 or spot <= 0 or strike <= 0:
        raise ValueError("spot, strike, maturity, and volatility must be positive")
    if option not in {"call", "put"}:
        raise ValueError("option must be 'call' or 'put'")
    rng = np.random.default_rng(seed)
    shocks = rng.standard_normal(paths)
    terminal = spot * np.exp(
        (rate - dividend_yield - 0.5 * volatility**2) * maturity
        + volatility * sqrt(maturity) * shocks
    )
    payoff = np.maximum(terminal - strike, 0.0)
    if option == "put":
        payoff = np.maximum(strike - terminal, 0.0)
    discounted = exp(-rate * maturity) * payoff
    return float(np.mean(discounted)), float(np.std(discounted, ddof=1) / sqrt(paths))


def put_call_parity_residual(
    call: float,
    put: float,
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    dividend_yield: float = 0.0,
) -> float:
    """Return the residual of dividend-adjusted European put-call parity."""
    return call - put - spot * exp(-dividend_yield * maturity) + strike * exp(-rate * maturity)


def bsm_reference_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    option: str = "call",
    dividend_yield: float = 0.0,
) -> float:
    """Named reference used by model-comparison reports."""
    return black_scholes_price(spot, strike, maturity, rate, volatility, option, dividend_yield)
