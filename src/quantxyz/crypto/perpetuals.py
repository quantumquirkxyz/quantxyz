"""Perpetual-futures funding and basis arithmetic."""

from __future__ import annotations


def funding_cash_flow(notional: float, funding_rate: float, long: bool = True) -> float:
    """Cash flow over one funding interval; positive means received."""
    if notional < 0:
        raise ValueError("notional must be non-negative")
    return -notional * funding_rate if long else notional * funding_rate


def annualized_basis(spot: float, future: float, days: float) -> float:
    """Annualize simple futures basis using a 365-day convention."""
    if spot <= 0 or future <= 0 or days <= 0:
        raise ValueError("prices and days must be positive")
    return (future / spot - 1) * 365 / days
