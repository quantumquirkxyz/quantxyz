"""Small, transparent bootstrap routines for annual coupon instruments."""

from __future__ import annotations


def bootstrap_spot_rates(par_rates: list[float]) -> list[float]:
    """Bootstrap annual discrete spots from annual par coupon rates.

    The maturity-``n`` instrument pays its quoted par rate each year and one
    unit of principal at maturity. The result uses ``(1 + z_t)**(-t)``.
    """
    if not par_rates:
        raise ValueError("par_rates cannot be empty")
    spots: list[float] = []
    for maturity, par in enumerate(par_rates, start=1):
        coupon_sum = sum(par / (1.0 + spots[j]) ** (j + 1) for j in range(maturity - 1))
        discount = (1.0 - coupon_sum) / (1.0 + par)
        if discount <= 0:
            raise ValueError("instruments imply a non-positive discount factor")
        spots.append(discount ** (-1.0 / maturity) - 1.0)
    return spots


def forward_rate(zero_t: float, zero_t1: float, t: float, t1: float) -> float:
    """Compute the annualized discrete forward rate from two zero rates."""
    if not 0 <= t < t1:
        raise ValueError("require 0 <= t < t1")
    discount_t = (1 + zero_t) ** (-t)
    discount_t1 = (1 + zero_t1) ** (-t1)
    return (discount_t / discount_t1) ** (1 / (t1 - t)) - 1
