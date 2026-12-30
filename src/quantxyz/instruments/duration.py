"""Bond duration and DV01 calculations.

For continuously compounded discounting, ``P(y) = sum CF_t exp(-y t)``.
The modified duration is ``-P'(y) / P(y)`` and DV01 is ``-P'(y) * 1e-4``.
"""

from __future__ import annotations

from collections.abc import Sequence
from math import exp


def modified_duration(
    cash_flows: Sequence[float], yield_rate: float, periods_per_year: int = 1
) -> float:
    """Return modified duration in years under continuous compounding."""
    if periods_per_year <= 0:
        raise ValueError("periods_per_year must be positive")
    price = sum(
        cash_flow * exp(-yield_rate * (index + 1) / periods_per_year)
        for index, cash_flow in enumerate(cash_flows)
    )
    if price <= 0:
        raise ValueError("present value must be positive")
    return (
        sum(
            (index + 1)
            / periods_per_year
            * cash_flow
            * exp(-yield_rate * (index + 1) / periods_per_year)
            for index, cash_flow in enumerate(cash_flows)
        )
        / price
    )


def dv01(cash_flows: Sequence[float], yield_rate: float, periods_per_year: int = 1) -> float:
    """Return the absolute price change for a one-basis-point yield increase."""
    from quantxyz.instruments.bonds import present_value

    price = present_value(list(cash_flows), yield_rate, periods_per_year)
    return float(price * modified_duration(cash_flows, yield_rate, periods_per_year) * 1e-4)
