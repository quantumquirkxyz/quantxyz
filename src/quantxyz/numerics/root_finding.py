"""Deterministic one-dimensional root-finding algorithms."""

from __future__ import annotations

from collections.abc import Callable


def bisection(
    function: Callable[[float], float],
    left: float,
    right: float,
    *,
    tolerance: float = 1e-12,
    max_iterations: int = 200,
) -> tuple[float, int]:
    """Find a bracketed root and return ``(root, iterations)``.

    The function must have opposite signs at the endpoints. The implementation
    never leaves the original bracket, which makes it slower than Newton's
    method but robust when a derivative is unavailable or poorly scaled.
    """
    if tolerance <= 0 or max_iterations < 1 or left >= right:
        raise ValueError("invalid bisection controls")
    f_left = float(function(left))
    f_right = float(function(right))
    if f_left == 0.0:
        return left, 0
    if f_right == 0.0:
        return right, 0
    if f_left * f_right > 0.0:
        raise ValueError("the endpoints must bracket a root")
    for iteration in range(1, max_iterations + 1):
        midpoint = 0.5 * (left + right)
        f_midpoint = float(function(midpoint))
        if abs(f_midpoint) <= tolerance or 0.5 * (right - left) <= tolerance:
            return midpoint, iteration
        if f_left * f_midpoint < 0.0:
            right, f_right = midpoint, f_midpoint
        else:
            left, f_left = midpoint, f_midpoint
    raise RuntimeError("bisection did not converge within max_iterations")


def newton(
    function: Callable[[float], float],
    derivative: Callable[[float], float],
    initial: float,
    *,
    tolerance: float = 1e-12,
    max_iterations: int = 100,
) -> tuple[float, int]:
    """Find a root with Newton--Raphson and return ``(root, iterations)``."""
    if tolerance <= 0 or max_iterations < 1:
        raise ValueError("invalid Newton controls")
    value = float(initial)
    for iteration in range(1, max_iterations + 1):
        residual = float(function(value))
        if abs(residual) <= tolerance:
            return value, iteration - 1
        slope = float(derivative(value))
        if slope == 0.0:
            raise ZeroDivisionError("Newton derivative is zero")
        next_value = value - residual / slope
        if abs(next_value - value) <= tolerance:
            return next_value, iteration
        value = next_value
    raise RuntimeError("Newton did not converge within max_iterations")
