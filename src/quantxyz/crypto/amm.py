"""Constant-product AMM calculations with explicit fee accounting."""

from __future__ import annotations

from dataclasses import dataclass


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
