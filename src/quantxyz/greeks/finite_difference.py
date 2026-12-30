"""Central finite-difference Greeks for cross-checking analytical models."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

PriceFunction = Callable[[float, float, float, float, float], float]


@dataclass(frozen=True, slots=True)
class FiniteDifferenceGreeks:
    """First and second numerical sensitivities of a scalar price."""

    delta: float
    gamma: float
    vega: float
    theta: float
    rho: float


def finite_difference_greeks(
    price: PriceFunction,
    *,
    spot: float,
    volatility: float,
    maturity: float,
    rate: float,
    spot_bump: float = 1e-3,
    volatility_bump: float = 1e-4,
    time_bump: float = 1e-5,
    rate_bump: float = 1e-4,
) -> FiniteDifferenceGreeks:
    """Estimate Greeks using central differences where the domain permits.

    ``theta`` uses the desk convention ``dV/dt = -dV/dT``: calendar time
    advances while the contractual maturity is fixed. Bumps are absolute and
    must be small relative to the experiment's units.
    """
    if spot <= 0 or volatility < 0 or maturity <= time_bump:
        raise ValueError("spot must be positive, volatility non-negative, and maturity > time_bump")
    if min(spot_bump, volatility_bump, time_bump, rate_bump) <= 0:
        raise ValueError("all bumps must be positive")
    base = price(spot, volatility, maturity, rate, 0.0)
    up_s = price(spot + spot_bump, volatility, maturity, rate, 0.0)
    down_s = price(spot - spot_bump, volatility, maturity, rate, 0.0)
    up_v = price(spot, volatility + volatility_bump, maturity, rate, 0.0)
    down_v = price(spot, max(volatility - volatility_bump, 0.0), maturity, rate, 0.0)
    up_t = price(spot, volatility, maturity + time_bump, rate, 0.0)
    down_t = price(spot, volatility, maturity - time_bump, rate, 0.0)
    up_r = price(spot, volatility, maturity, rate + rate_bump, 0.0)
    down_r = price(spot, volatility, maturity, rate - rate_bump, 0.0)
    return FiniteDifferenceGreeks(
        delta=(up_s - down_s) / (2 * spot_bump),
        gamma=(up_s - 2 * base + down_s) / spot_bump**2,
        vega=(up_v - down_v) / (2 * volatility_bump),
        theta=-(up_t - down_t) / (2 * time_bump),
        rho=(up_r - down_r) / (2 * rate_bump),
    )
