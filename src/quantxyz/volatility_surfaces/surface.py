"""Typed volatility-surface contracts and a deterministic grid surface."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol


class VolatilitySurface(Protocol):
    """Protocol for a volatility surface indexed by maturity and strike."""

    def volatility(self, maturity: float, strike: float) -> float:
        """Return implied volatility for a maturity/strike pair."""


@dataclass(frozen=True, slots=True)
class GridVolatilitySurface:
    """Piecewise-linear surface on sorted maturities and strikes.

    Values outside the grid are rejected rather than silently extrapolated.
    This makes research experiments explicit about their calibration domain.
    """

    maturities: tuple[float, ...]
    strikes: tuple[float, ...]
    values: tuple[tuple[float, ...], ...]

    def __post_init__(self) -> None:
        if not self.maturities or not self.strikes:
            raise ValueError("maturities and strikes cannot be empty")
        if tuple(sorted(self.maturities)) != self.maturities or any(
            t <= 0 for t in self.maturities
        ):
            raise ValueError("maturities must be strictly positive and sorted")
        if tuple(sorted(self.strikes)) != self.strikes or any(k <= 0 for k in self.strikes):
            raise ValueError("strikes must be strictly positive and sorted")
        if len(set(self.maturities)) != len(self.maturities) or len(set(self.strikes)) != len(
            self.strikes
        ):
            raise ValueError("maturities and strikes must be unique")
        if len(self.values) != len(self.maturities) or any(
            len(row) != len(self.strikes) for row in self.values
        ):
            raise ValueError("values must have shape (len(maturities), len(strikes))")
        if any(value < 0 for row in self.values for value in row):
            raise ValueError("volatilities must be non-negative")

    def volatility(self, maturity: float, strike: float) -> float:
        if not self.maturities[0] <= maturity <= self.maturities[-1]:
            raise ValueError("maturity is outside the surface domain")
        if not self.strikes[0] <= strike <= self.strikes[-1]:
            raise ValueError("strike is outside the surface domain")
        i0, i1, wt = _bracket(self.maturities, maturity)
        j0, j1, wk = _bracket(self.strikes, strike)
        v00 = self.values[i0][j0]
        v01 = self.values[i0][j1]
        v10 = self.values[i1][j0]
        v11 = self.values[i1][j1]
        return (1 - wt) * ((1 - wk) * v00 + wk * v01) + wt * ((1 - wk) * v10 + wk * v11)


def _bracket(points: Sequence[float], value: float) -> tuple[int, int, float]:
    for index in range(len(points) - 1):
        left, right = points[index], points[index + 1]
        if left <= value <= right:
            if right == left:
                return index, index, 0.0
            return index, index + 1, (value - left) / (right - left)
    return len(points) - 1, len(points) - 1, 0.0
