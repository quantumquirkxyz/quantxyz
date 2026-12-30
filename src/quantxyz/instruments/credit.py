"""Reduced-form credit-risk primitives."""

from __future__ import annotations

from math import exp


def survival_probability(hazard_rate: float, time: float) -> float:
    """Return ``S(t)=exp(-lambda*t)`` for a constant hazard rate."""
    if hazard_rate < 0 or time < 0:
        raise ValueError("hazard_rate and time must be non-negative")
    return exp(-hazard_rate * time)


def default_probability(hazard_rate: float, time: float) -> float:
    """Return the cumulative default probability ``1-S(t)``."""
    return 1.0 - survival_probability(hazard_rate, time)


def hazard_from_spread(spread: float, recovery_rate: float) -> float:
    """Use the flat-spread approximation ``lambda ~= spread/(1-R)``."""
    if spread < 0 or not 0 <= recovery_rate < 1:
        raise ValueError("spread must be non-negative and recovery must lie in [0, 1)")
    if recovery_rate == 1:
        raise ValueError("recovery_rate cannot equal one")
    return spread / (1.0 - recovery_rate)
