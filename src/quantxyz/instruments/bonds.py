"""Deterministic fixed-income cash-flow calculations."""

from __future__ import annotations

from math import exp


def present_value(cash_flows: list[float], rate: float, periods_per_year: int = 1) -> float:
    """Discount equally spaced cash flows with a continuously compounded rate."""
    if periods_per_year <= 0:
        raise ValueError("periods_per_year must be positive")
    if rate <= -1:
        raise ValueError("rate must be greater than -1")
    return sum(cf * exp(-rate * (i + 1) / periods_per_year) for i, cf in enumerate(cash_flows))


def macaulay_duration(cash_flows: list[float], rate: float, periods_per_year: int = 1) -> float:
    """Return the present-value weighted time of the cash flows."""
    price = present_value(cash_flows, rate, periods_per_year)
    if price <= 0:
        raise ValueError("cash flows must have positive present value")
    weighted = sum(
        ((i + 1) / periods_per_year) * cf * exp(-rate * (i + 1) / periods_per_year)
        for i, cf in enumerate(cash_flows)
    )
    return weighted / price


def convexity(cash_flows: list[float], rate: float, periods_per_year: int = 1) -> float:
    """Return the continuous-compounding second price derivative divided by price."""
    price = present_value(cash_flows, rate, periods_per_year)
    weighted = sum(
        (((i + 1) / periods_per_year) ** 2) * cf * exp(-rate * (i + 1) / periods_per_year)
        for i, cf in enumerate(cash_flows)
    )
    return weighted / price
