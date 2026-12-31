"""Constant-product AMM calculations with explicit fee accounting."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from math import sqrt


@dataclass(frozen=True, slots=True)
class SwapResult:
    amount_out: float
    reserve_in_after: float
    reserve_out_after: float
    fee_paid: float


def constant_product_swap(
    reserve_in: float, reserve_out: float, amount_in: float, fee: float = 0.003
) -> SwapResult:
    """Return output for an input-side swap under ``x*y=k``."""
    if min(reserve_in, reserve_out, amount_in) <= 0 or not 0 <= fee < 1:
        raise ValueError("reserves and amount must be positive; fee must lie in [0, 1)")
    fee_paid = amount_in * fee
    effective = amount_in - fee_paid
    amount_out = reserve_out * effective / (reserve_in + effective)
    return SwapResult(amount_out, reserve_in + amount_in, reserve_out - amount_out, fee_paid)


def marginal_price(reserve_in: float, reserve_out: float) -> float:
    """Return output units per input unit at the infinitesimal limit."""
    if min(reserve_in, reserve_out) <= 0:
        raise ValueError("reserves must be positive")
    return reserve_out / reserve_in


def lp_path_pnl(
    reserve_x: float,
    reserve_y: float,
    prices_y_per_x: Sequence[float],
    fee_income_y: Sequence[float] | None = None,
) -> dict[str, tuple[float, ...]]:
    """Mark a constant-product LP through an external price path.

    The pool is assumed to be arbitraged back to ``x*y=k`` at each observed
    price. ``fee_income_y`` is an explicit cash-flow series; it is never
    silently conflated with mark-to-market P&L.
    """
    if reserve_x <= 0 or reserve_y <= 0 or not prices_y_per_x:
        raise ValueError("initial reserves and prices must be positive")
    prices = tuple(float(price) for price in prices_y_per_x)
    if any(price <= 0 for price in prices):
        raise ValueError("prices must be positive")
    fees = tuple(float(value) for value in (fee_income_y or [0.0] * len(prices)))
    if len(fees) != len(prices) or any(value < 0 for value in fees):
        raise ValueError("fee income must align with prices and be non-negative")
    invariant = reserve_x * reserve_y
    initial_price = reserve_y / reserve_x
    hodl_values = tuple(reserve_x * initial_price * price + reserve_y for price in prices)
    pool_values = tuple(2.0 * sqrt(invariant * price) for price in prices)
    cumulative_fees = []
    running = 0.0
    for fee in fees:
        running += fee
        cumulative_fees.append(running)
    total_values = tuple(value + fee for value, fee in zip(pool_values, cumulative_fees))
    pnl = tuple(value - hodl for value, hodl in zip(total_values, hodl_values))
    return {
        "pool_value_y": pool_values,
        "hodl_value_y": hodl_values,
        "cumulative_fee_income_y": tuple(cumulative_fees),
        "lp_pnl_vs_hodl_y": pnl,
    }
