"""Conditional-variance recursions for volatility lecture examples."""

from __future__ import annotations


def garch11_variance(
    omega: float,
    alpha: float,
    beta: float,
    previous_return: float,
    previous_variance: float,
) -> float:
    """Compute omega + alpha * epsilon_(t-1)^2 + beta * h_(t-1)."""
    if min(omega, alpha, beta, previous_variance) < 0:
        raise ValueError("variance parameters and previous variance must be non-negative")
    if alpha + beta >= 1:
        raise ValueError("stationarity requires alpha + beta < 1")
    return float(omega + alpha * previous_return**2 + beta * previous_variance)
