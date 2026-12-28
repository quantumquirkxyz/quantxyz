"""Transparent transaction-cost calculations."""

from __future__ import annotations


def proportional_cost(notional: float, rate: float) -> float:
    """Return a non-negative cost for a notional and decimal rate."""
    if notional < 0 or rate < 0:
        raise ValueError("notional and rate must be non-negative")
    return notional * rate


def net_return(gross_return: float, turnover: float, cost_rate: float) -> float:
    """Return simple net return after proportional turnover costs."""
    if turnover < 0 or cost_rate < 0:
        raise ValueError("turnover and cost_rate must be non-negative")
    return gross_return - turnover * cost_rate
