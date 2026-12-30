"""Necessary static-arbitrage diagnostics for an implied-volatility grid."""

from __future__ import annotations

from dataclasses import dataclass
from math import exp

from quantxyz.pricing import black_scholes_price

from .surface import VolatilitySurface


@dataclass(frozen=True, slots=True)
class SurfaceDiagnostic:
    """One diagnostic finding; ``passed`` means the necessary condition held."""

    name: str
    passed: bool
    message: str


def diagnose_static_arbitrage(
    surface: VolatilitySurface,
    *,
    spot: float,
    rate: float,
    dividend_yield: float,
    maturities: tuple[float, ...],
    strikes: tuple[float, ...],
    tolerance: float = 1e-10,
) -> tuple[SurfaceDiagnostic, ...]:
    """Check non-negative vol, calendar total variance, and call convexity.

    These are necessary diagnostics on the supplied finite grid, not a proof
    that an interpolated surface is globally arbitrage-free.
    """
    if spot <= 0 or not maturities or not strikes:
        raise ValueError("spot must be positive and grids must be non-empty")
    vols = [[surface.volatility(t, k) for k in strikes] for t in maturities]
    nonnegative = all(v >= 0 for row in vols for v in row)
    results = [
        SurfaceDiagnostic(
            "non_negative_volatility", nonnegative, "all grid volatilities are non-negative"
        )
    ]

    calendar_ok = True
    for i in range(len(maturities) - 1):
        for j in range(len(strikes)):
            if (
                vols[i + 1][j] ** 2 * maturities[i + 1] + tolerance
                < vols[i][j] ** 2 * maturities[i]
            ):
                calendar_ok = False
    results.append(
        SurfaceDiagnostic(
            "calendar_total_variance", calendar_ok, "total variance is non-decreasing on the grid"
        )
    )

    convexity_ok = True
    for t, row in zip(maturities, vols):
        calls = [
            black_scholes_price(spot, k, t, rate, sigma, "call", dividend_yield)
            for k, sigma in zip(strikes, row)
        ]
        discount = exp(-rate * t)
        for i in range(1, len(strikes) - 1):
            left_slope = (calls[i] - calls[i - 1]) / (strikes[i] - strikes[i - 1])
            right_slope = (calls[i + 1] - calls[i]) / (strikes[i + 1] - strikes[i])
            if right_slope + tolerance < left_slope:
                convexity_ok = False
        if calls and (
            calls[0] < max(spot * exp(-dividend_yield * t) - strikes[0] * discount, 0.0) - tolerance
        ):
            convexity_ok = False
    results.append(
        SurfaceDiagnostic(
            "call_convexity", convexity_ok, "call prices are convex on the strike grid"
        )
    )
    return tuple(results)
