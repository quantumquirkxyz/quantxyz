"""Plain-vanilla interest-rate swap cash-flow calculations."""

from __future__ import annotations

from collections.abc import Sequence


def swap_fixed_leg_pv(
    notional: float, fixed_rate: float, discount_factors: Sequence[float], accrual: float
) -> float:
    """Discount fixed coupons: ``N*K*alpha*sum DF_i``."""
    if notional <= 0 or accrual <= 0 or fixed_rate < 0:
        raise ValueError("notional and accrual must be positive; rate must be non-negative")
    if not discount_factors or any(factor <= 0 for factor in discount_factors):
        raise ValueError("discount factors must be positive and non-empty")
    return float(notional * fixed_rate * accrual * sum(discount_factors))


def par_swap_rate(discount_factors: Sequence[float], accrual: float) -> float:
    """Return the par fixed rate for unit notional and unit floating payment."""
    if accrual <= 0 or not discount_factors or any(factor <= 0 for factor in discount_factors):
        raise ValueError("accrual and discount factors must be positive")
    annuity = accrual * sum(discount_factors)
    return float((1.0 - discount_factors[-1]) / annuity)
