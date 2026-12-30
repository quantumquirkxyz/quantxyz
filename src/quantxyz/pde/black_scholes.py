"""A conservative finite-difference Black--Scholes reference solver.

The solver uses backward Euler time stepping on the log-price coordinate.  It
prices a European vanilla option under constant ``rate``, ``volatility``, and
continuous ``dividend_yield``.  The far-field boundaries are the asymptotic
Black--Scholes boundaries; they are not suitable for barriers, American
exercise, stochastic volatility, or discontinuous payoffs.
"""

from __future__ import annotations

from math import exp, log

import numpy as np

from quantxyz.pricing import black_scholes_price


def finite_difference_black_scholes_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    *,
    option: str = "call",
    dividend_yield: float = 0.0,
    space_steps: int = 200,
    time_steps: int = 200,
    spot_min: float | None = None,
    spot_max: float | None = None,
) -> float:
    """Price a European option by an implicit finite-difference scheme.

    The transformed PDE is solved on ``[spot_min, spot_max]`` and marched from
    maturity to time zero.  The default domain is ``[spot/5, 5*spot]`` with a
    minimum width that also contains the strike.  Increasing both grid counts
    should reduce discretization error, subject to boundary truncation.
    """
    _validate_inputs(spot, strike, maturity, rate, volatility, option, space_steps, time_steps)
    if maturity == 0:
        return max(spot - strike, 0.0) if option == "call" else max(strike - spot, 0.0)
    if volatility == 0:
        return black_scholes_price(spot, strike, maturity, rate, volatility, option, dividend_yield)

    lower = spot_min if spot_min is not None else min(spot / 5.0, strike / 5.0)
    upper = spot_max if spot_max is not None else max(5.0 * spot, 5.0 * strike)
    if (
        lower <= 0
        or upper <= lower
        or not (lower < min(spot, strike) and max(spot, strike) < upper)
    ):
        raise ValueError("the price domain must be positive and strictly contain spot and strike")

    log_grid = np.linspace(log(lower), log(upper), space_steps + 1)
    prices = np.exp(log_grid)
    terminal = (
        np.maximum(prices - strike, 0.0) if option == "call" else np.maximum(strike - prices, 0.0)
    )
    dt = maturity / time_steps
    dx = float(log_grid[1] - log_grid[0])
    diffusion = 0.5 * volatility**2 / dx**2
    drift = (rate - dividend_yield - 0.5 * volatility**2) / (2.0 * dx)
    diagonal = 1.0 / dt + rate + 2.0 * diffusion / dt * 0.0
    # Coefficients are written in PDE units: V_t + a V_xx + b V_x - rV = 0.
    a = 0.5 * volatility**2
    b = rate - dividend_yield - 0.5 * volatility**2
    lower_diag = -dt * (a / dx**2 - b / (2.0 * dx))
    main_diag = 1.0 + dt * (2.0 * a / dx**2 + rate)
    upper_diag = -dt * (a / dx**2 + b / (2.0 * dx))
    del diffusion, drift, diagonal

    interior_count = space_steps - 1
    matrix = np.diag(np.full(interior_count, main_diag))
    matrix += np.diag(np.full(interior_count - 1, lower_diag), -1)
    matrix += np.diag(np.full(interior_count - 1, upper_diag), 1)

    for step in range(time_steps):
        time_to_maturity = maturity - step * dt
        left = 0.0 if option == "call" else strike * exp(-rate * time_to_maturity)
        right = upper - strike * exp(-rate * time_to_maturity) if option == "call" else 0.0
        rhs = terminal[1:-1].copy()
        rhs[0] -= lower_diag * left
        rhs[-1] -= upper_diag * right
        interior = np.linalg.solve(matrix, rhs)
        terminal = np.concatenate(([left], interior, [right]))

    return float(np.interp(spot, prices, terminal))


def _validate_inputs(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    option: str,
    space_steps: int,
    time_steps: int,
) -> None:
    if spot <= 0 or strike <= 0:
        raise ValueError("spot and strike must be positive")
    if maturity < 0 or volatility < 0:
        raise ValueError("maturity and volatility must be non-negative")
    if option not in {"call", "put"}:
        raise ValueError("option must be 'call' or 'put'")
    if space_steps < 3 or time_steps < 1:
        raise ValueError("space_steps must be at least 3 and time_steps at least 1")
