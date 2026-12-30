"""Small, explicit quadrature rules for teaching and diagnostics."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np


def composite_trapezoid(
    function: Callable[[float], float], left: float, right: float, *, intervals: int
) -> float:
    """Approximate an integral using equally spaced trapezoids."""
    if intervals < 1 or left >= right:
        raise ValueError("intervals must be positive and left must be less than right")
    grid = np.linspace(left, right, intervals + 1)
    values = np.asarray([function(float(x)) for x in grid], dtype=float)
    return float(np.trapezoid(values, grid))


def composite_simpson(
    function: Callable[[float], float], left: float, right: float, *, intervals: int
) -> float:
    """Approximate an integral using composite Simpson's rule."""
    if intervals < 2 or intervals % 2 or left >= right:
        raise ValueError("intervals must be a positive even integer")
    grid = np.linspace(left, right, intervals + 1)
    values = np.asarray([function(float(x)) for x in grid], dtype=float)
    step = (right - left) / intervals
    return float(
        step
        / 3.0
        * (values[0] + values[-1] + 4.0 * values[1:-1:2].sum() + 2.0 * values[2:-1:2].sum())
    )
