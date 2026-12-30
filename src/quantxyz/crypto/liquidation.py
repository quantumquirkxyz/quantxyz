"""Simplified isolated-margin liquidation arithmetic."""

from __future__ import annotations


def liquidation_price(
    entry_price: float, leverage: float, maintenance_margin: float, *, long: bool = True
) -> float:
    """Estimate liquidation price, excluding fees and mark-price differences."""
    if entry_price <= 0 or leverage <= 1 or not 0 <= maintenance_margin < 1:
        raise ValueError("invalid entry, leverage, or maintenance margin")
    move = (1 / leverage) - maintenance_margin
    return entry_price * (1 - move if long else 1 + move)
