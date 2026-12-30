"""Deterministic low-order ARIMA building blocks."""

from __future__ import annotations

from collections.abc import Sequence


def ar1_one_step(last_value: float, intercept: float, coefficient: float) -> float:
    """Forecast ``X_(t+1)=c+phi X_t`` for an AR(1) model."""
    if abs(coefficient) >= 1:
        raise ValueError("coefficient must be inside the stationary interval")
    return float(intercept + coefficient * last_value)


def ar1_multi_step(
    last_value: float, intercept: float, coefficient: float, steps: int
) -> list[float]:
    """Return recursive AR(1) forecasts without mutating input state."""
    if steps < 1:
        raise ValueError("steps must be positive")
    forecasts: list[float] = []
    current = last_value
    for _ in range(steps):
        current = ar1_one_step(current, intercept, coefficient)
        forecasts.append(current)
    return forecasts


def moving_average(values: Sequence[float], window: int) -> list[float]:
    """Compute trailing arithmetic means, returning one value per complete window."""
    if window <= 0 or len(values) < window:
        raise ValueError("window must be positive and no larger than values")
    return [
        float(sum(values[index - window + 1 : index + 1]) / window)
        for index in range(window - 1, len(values))
    ]
