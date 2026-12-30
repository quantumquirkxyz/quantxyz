"""Closed-form Merton portfolio control and quadratic execution schedules."""

from __future__ import annotations

import numpy as np


def optimal_risky_fraction(
    expected_return: float, risk_free: float, volatility: float, risk_aversion: float
) -> float:
    """Return Merton's CRRA risky fraction ``(μ-r)/(γσ²)``."""
    if volatility <= 0 or risk_aversion <= 0 or not np.isfinite(expected_return + risk_free):
        raise ValueError("volatility and risk aversion must be positive")
    return float((expected_return - risk_free) / (risk_aversion * volatility**2))


def merton_hjb_residual(
    wealth: float,
    value: float,
    value_first: float,
    value_second: float,
    expected_return: float,
    risk_free: float,
    volatility: float,
    risk_aversion: float,
) -> float:
    """Evaluate the portfolio part of the HJB first-order condition residual."""
    if wealth <= 0 or volatility <= 0 or risk_aversion <= 0:
        raise ValueError("wealth, volatility, and risk aversion must be positive")
    fraction = optimal_risky_fraction(expected_return, risk_free, volatility, risk_aversion)
    portfolio_term = risk_free * wealth * value_first
    portfolio_term += fraction * wealth * (expected_return - risk_free) * value_first
    portfolio_term += 0.5 * (fraction * wealth * volatility) ** 2 * value_second
    return float(portfolio_term - value)


def optimal_execution_schedule(
    initial_inventory: float, horizon: float, penalty: float, steps: int
) -> np.ndarray:
    """Return the deterministic linear-quadratic liquidation schedule.

    The simple schedule is the zero-risk benchmark: inventory decays linearly
    to zero. A Cartea--Jaimungal implementation can use it as the reference
    before adding stochastic alpha, spread, and inventory-risk terms.
    """
    if initial_inventory < 0 or horizon <= 0 or penalty <= 0 or steps < 2:
        raise ValueError("inventory must be non-negative and horizon, penalty, steps valid")
    return np.linspace(initial_inventory, 0.0, steps)
