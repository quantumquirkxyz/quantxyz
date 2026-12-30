"""Discount-curve contracts.

Rates are continuously compounded and expressed per year. A flat curve is
useful for analytical tests; it is not a replacement for a market curve.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import exp, log
from typing import Protocol


class DiscountCurve(Protocol):
    """Protocol for a positive discount factor curve."""

    def discount_factor(self, maturity: float) -> float:
        """Return the time-zero discount factor for a maturity in years."""

    def zero_rate(self, maturity: float) -> float:
        """Return the continuously compounded zero rate."""


@dataclass(frozen=True, slots=True)
class FlatDiscountCurve:
    """Flat continuously compounded zero-rate curve."""

    rate: float

    def discount_factor(self, maturity: float) -> float:
        if maturity < 0:
            raise ValueError("maturity must be non-negative")
        return exp(-self.rate * maturity)

    def zero_rate(self, maturity: float) -> float:
        if maturity < 0:
            raise ValueError("maturity must be non-negative")
        if maturity == 0:
            return self.rate
        return -log(self.discount_factor(maturity)) / maturity
