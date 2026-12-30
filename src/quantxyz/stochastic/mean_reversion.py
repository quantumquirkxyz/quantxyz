"""Exact transition utilities for the Ornstein--Uhlenbeck process."""

from __future__ import annotations

from math import exp, sqrt


def ou_transition(
    value: float,
    long_run_mean: float,
    speed: float,
    volatility: float,
    horizon: float,
) -> tuple[float, float]:
    """Return the conditional mean and variance over one OU horizon."""
    if speed <= 0.0 or volatility < 0.0 or horizon < 0.0:
        raise ValueError("speed, volatility, and horizon have invalid values")
    decay = exp(-speed * horizon)
    mean = long_run_mean + (value - long_run_mean) * decay
    variance = volatility**2 / (2.0 * speed) * (1.0 - decay**2)
    return mean, variance


def ou_sample(
    value: float,
    long_run_mean: float,
    speed: float,
    volatility: float,
    horizon: float,
    shock: float,
) -> float:
    """Draw one exact OU transition from a supplied standard-normal shock."""
    mean, variance = ou_transition(value, long_run_mean, speed, volatility, horizon)
    return mean + sqrt(variance) * shock
