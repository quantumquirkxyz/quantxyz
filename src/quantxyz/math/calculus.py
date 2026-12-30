"""Numerical calculus primitives used by the foundations notebooks."""

from __future__ import annotations

from collections.abc import Callable


def central_derivative(function: Callable[[float], float], x: float, step: float = 1e-6) -> float:
    """Approximate f'(x) with a symmetric finite difference."""
    if step <= 0.0:
        raise ValueError("step must be positive")
    return float((function(x + step) - function(x - step)) / (2.0 * step))


def trapezoid(
    function: Callable[[float], float], left: float, right: float, intervals: int = 100
) -> float:
    """Integrate a scalar function with the composite trapezoid rule."""
    if right <= left or intervals < 1:
        raise ValueError("right must exceed left and intervals must be positive")
    width = (right - left) / intervals
    total = 0.5 * (function(left) + function(right))
    total += sum(function(left + index * width) for index in range(1, intervals))
    return float(width * total)
