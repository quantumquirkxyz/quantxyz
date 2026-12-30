"""Minimal European option instrument.

The object deliberately stores conventions explicitly. It is an instrument
description, not a pricing model; pricing remains in :mod:`quantxyz.pricing`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

OptionType = Literal["call", "put"]


@dataclass(frozen=True, slots=True)
class EuropeanOption:
    """European vanilla option with continuous carry convention."""

    strike: float
    maturity: float
    option: OptionType = "call"
    contract_multiplier: float = 1.0

    def __post_init__(self) -> None:
        if self.strike <= 0:
            raise ValueError("strike must be positive")
        if self.maturity < 0:
            raise ValueError("maturity must be non-negative")
        if self.option not in ("call", "put"):
            raise ValueError("option must be 'call' or 'put'")
        if self.contract_multiplier <= 0:
            raise ValueError("contract_multiplier must be positive")

    def payoff(self, spot_at_expiry: float) -> float:
        """Return the contract payoff for a non-negative terminal spot."""
        if spot_at_expiry < 0:
            raise ValueError("spot_at_expiry must be non-negative")
        intrinsic = (
            max(spot_at_expiry - self.strike, 0.0)
            if self.option == "call"
            else max(self.strike - spot_at_expiry, 0.0)
        )
        return self.contract_multiplier * intrinsic
