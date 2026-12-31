"""Reduced-form CDS valuation under a flat hazard and discount curve."""

from __future__ import annotations

from math import exp


def cds_legs(
    hazard_rate: float,
    recovery_rate: float,
    discount_rate: float,
    maturity: float,
    payment_frequency: int = 4,
) -> tuple[float, float]:
    """Return default-leg and premium-annuity values for unit notional."""
    if hazard_rate < 0 or discount_rate < 0 or maturity <= 0:
        raise ValueError("rates must be non-negative and maturity must be positive")
    if not 0 <= recovery_rate < 1 or payment_frequency < 1:
        raise ValueError("invalid recovery or payment frequency")
    periods = round(maturity * payment_frequency)
    dt = 1.0 / payment_frequency
    default_leg = 0.0
    premium_annuity = 0.0
    for index in range(1, periods + 1):
        time = index * dt
        survival_previous = exp(-hazard_rate * (time - dt))
        survival_current = exp(-hazard_rate * time)
        discount = exp(-discount_rate * time)
        default_leg += (1.0 - recovery_rate) * (survival_previous - survival_current) * discount
        premium_annuity += dt * survival_current * discount
    return default_leg, premium_annuity


def cds_par_spread(
    hazard_rate: float,
    recovery_rate: float,
    discount_rate: float,
    maturity: float,
    payment_frequency: int = 4,
) -> float:
    """Return the spread that equates premium and protection legs."""
    default_leg, premium_annuity = cds_legs(
        hazard_rate, recovery_rate, discount_rate, maturity, payment_frequency
    )
    if premium_annuity <= 0:
        raise ValueError("premium annuity must be positive")
    return default_leg / premium_annuity


def cds_recovery_sensitivity(
    hazard_rate: float,
    recovery_rate: float,
    discount_rate: float,
    maturity: float,
    bump: float = 0.01,
) -> float:
    """Return a central finite-difference sensitivity of the par spread."""
    if bump <= 0 or recovery_rate - bump < 0 or recovery_rate + bump >= 1:
        raise ValueError("recovery bump leaves the admissible interval")
    high = cds_par_spread(hazard_rate, recovery_rate + bump, discount_rate, maturity)
    low = cds_par_spread(hazard_rate, recovery_rate - bump, discount_rate, maturity)
    return (high - low) / (2.0 * bump)
