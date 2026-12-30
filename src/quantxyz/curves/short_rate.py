"""Simple short-rate model transition and bond-price helpers."""

from __future__ import annotations

from math import exp


def vasicek_mean(t: float, r0: float, kappa: float, theta: float) -> float:
    """Conditional mean of dr=kappa(theta-r)dt+sigma dW over horizon t."""
    if min(t, kappa) < 0:
        raise ValueError("t and kappa must be non-negative")
    return theta + (r0 - theta) * exp(-kappa * t)


def vasicek_bond_price(t: float, r0: float, kappa: float, theta: float, sigma: float) -> float:
    """Zero-coupon price in the constant-parameter Vasicek model."""
    if min(t, kappa, sigma) < 0:
        raise ValueError("t, kappa, and sigma must be non-negative")
    if t == 0:
        return 1.0
    b = (1 - exp(-kappa * t)) / kappa if kappa else t
    a = (
        (theta - sigma * sigma / (2 * kappa * kappa)) * (b - t)
        - sigma * sigma * b * b / (4 * kappa)
        if kappa
        else 0.0
    )
    return exp(a - b * r0)
