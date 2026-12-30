"""Fourier, Laplace, convolution, and characteristic-function primitives.

The routines are deliberately numerical and explicit about their integration
grid. They are useful teaching references, not a replacement for a production
FFT library with error control and aliasing diagnostics.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from typing import TypeAlias

import numpy as np

RealFunction: TypeAlias = Callable[[float], float]


def euler_formula(angle: float) -> complex:
    """Return ``exp(i * angle)`` and expose Euler's formula numerically."""
    return complex(np.cos(angle), np.sin(angle))


def fourier_transform(
    function: RealFunction,
    frequencies: Sequence[float] | np.ndarray,
    *,
    left: float = -10.0,
    right: float = 10.0,
    points: int = 4097,
) -> np.ndarray:
    """Approximate ``∫ f(x) exp(-iωx) dx`` on a uniform finite interval."""
    if right <= left or points < 3:
        raise ValueError("right must exceed left and points must be at least three")
    omega = np.asarray(frequencies, dtype=float)
    if omega.ndim != 1 or not np.isfinite(omega).all():
        raise ValueError("frequencies must be a finite one-dimensional array")
    grid = np.linspace(left, right, points)
    values = np.asarray([function(float(value)) for value in grid], dtype=float)
    if not np.isfinite(values).all():
        raise ValueError("function must return finite values on the integration grid")
    kernel = np.exp(-1j * omega[:, None] * grid[None, :])
    return np.trapezoid(kernel * values[None, :], grid, axis=1)


def laplace_transform(
    function: RealFunction,
    rates: Sequence[float] | np.ndarray,
    *,
    right: float = 30.0,
    points: int = 4097,
) -> np.ndarray:
    """Approximate ``∫_0^∞ f(t) exp(-st) dt`` on ``[0, right]``."""
    if right <= 0 or points < 3:
        raise ValueError("right must be positive and points must be at least three")
    rate_values = np.asarray(rates, dtype=float)
    if rate_values.ndim != 1 or not np.isfinite(rate_values).all() or np.any(rate_values < 0):
        raise ValueError("rates must be finite and non-negative")
    grid = np.linspace(0.0, right, points)
    values = np.asarray([function(float(value)) for value in grid], dtype=float)
    return np.trapezoid(np.exp(-rate_values[:, None] * grid[None, :]) * values, grid, axis=1)


def convolution(
    first: Sequence[float] | np.ndarray,
    second: Sequence[float] | np.ndarray,
    *,
    spacing: float = 1.0,
) -> np.ndarray:
    """Return a discrete linear convolution with explicit grid spacing."""
    left = np.asarray(first, dtype=float)
    right = np.asarray(second, dtype=float)
    if left.ndim != 1 or right.ndim != 1 or not left.size or not right.size:
        raise ValueError("convolution inputs must be non-empty vectors")
    if not np.isfinite(left).all() or not np.isfinite(right).all() or spacing <= 0:
        raise ValueError("inputs must be finite and spacing must be positive")
    return spacing * np.convolve(left, right, mode="full")


def normal_characteristic_function(
    frequencies: Sequence[float] | np.ndarray,
    *,
    mean: float = 0.0,
    variance: float = 1.0,
) -> np.ndarray:
    """Return ``φ(u)=exp(iuμ - 0.5u²σ²)`` for a Gaussian variable."""
    if variance < 0 or not np.isfinite(mean + variance):
        raise ValueError("mean must be finite and variance must be non-negative")
    values = np.asarray(frequencies, dtype=float)
    if values.ndim != 1 or not np.isfinite(values).all():
        raise ValueError("frequencies must be a finite one-dimensional array")
    return np.exp(1j * values * mean - 0.5 * variance * values**2)
