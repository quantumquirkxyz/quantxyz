"""Explicit small linear-system routines for numerical-method lessons."""

from __future__ import annotations

import numpy as np


def solve_tridiagonal(
    lower: np.ndarray, diagonal: np.ndarray, upper: np.ndarray, right_hand_side: np.ndarray
) -> np.ndarray:
    """Solve a non-singular tridiagonal system with the Thomas algorithm."""
    lower = np.asarray(lower, dtype=float).copy()
    diagonal = np.asarray(diagonal, dtype=float).copy()
    upper = np.asarray(upper, dtype=float).copy()
    rhs = np.asarray(right_hand_side, dtype=float).copy()
    n = diagonal.size
    if n < 2 or lower.size != n - 1 or upper.size != n - 1 or rhs.size != n:
        raise ValueError("incompatible tridiagonal dimensions")
    if not np.isfinite(np.concatenate((lower, diagonal, upper, rhs))).all():
        raise ValueError("system entries must be finite")
    for index in range(1, n):
        if diagonal[index - 1] == 0.0:
            raise ZeroDivisionError("zero pivot in tridiagonal elimination")
        multiplier = lower[index - 1] / diagonal[index - 1]
        diagonal[index] -= multiplier * upper[index - 1]
        rhs[index] -= multiplier * rhs[index - 1]
    if diagonal[-1] == 0.0:
        raise ZeroDivisionError("zero final pivot in tridiagonal elimination")
    result = np.empty(n, dtype=float)
    result[-1] = rhs[-1] / diagonal[-1]
    for index in range(n - 2, -1, -1):
        if diagonal[index] == 0.0:
            raise ZeroDivisionError("zero pivot in tridiagonal back substitution")
        result[index] = (rhs[index] - upper[index] * result[index + 1]) / diagonal[index]
    return result


def explicit_heat_step(values: np.ndarray, alpha: float, dt: float, dx: float) -> np.ndarray:
    """Advance interior values by one explicit heat-equation step."""
    values = np.asarray(values, dtype=float)
    if values.ndim != 1 or values.size < 3 or alpha < 0.0 or dt <= 0.0 or dx <= 0.0:
        raise ValueError("invalid heat-grid inputs")
    ratio = alpha * dt / dx**2
    if ratio > 0.5:
        raise ValueError("explicit heat step violates ratio <= 0.5")
    result = values.copy()
    result[1:-1] = (
        (1.0 - 2.0 * ratio) * values[1:-1]
        + ratio * values[:-2]
        + ratio * values[2:]
    )
    return result
