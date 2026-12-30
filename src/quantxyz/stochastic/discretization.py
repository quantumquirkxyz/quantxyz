"""Euler and Milstein discretizations for geometric Brownian motion."""

from __future__ import annotations

import numpy as np


def _validate(
    spot: float, drift: float, volatility: float, maturity: float, steps: int, paths: int
) -> None:
    if spot <= 0 or volatility < 0 or maturity <= 0 or steps <= 0 or paths <= 0:
        raise ValueError("invalid geometric Brownian motion parameters")


def simulate_gbm_euler(
    spot: float,
    drift: float,
    volatility: float,
    maturity: float,
    *,
    steps: int,
    paths: int,
    seed: int,
) -> np.ndarray:
    """Simulate GBM with Euler-Maruyama discretization."""
    _validate(spot, drift, volatility, maturity, steps, paths)
    rng = np.random.default_rng(seed)
    dt = maturity / steps
    result = np.empty((paths, steps + 1), dtype=float)
    result[:, 0] = spot
    for index in range(steps):
        d_w = np.sqrt(dt) * rng.normal(size=paths)
        result[:, index + 1] = result[:, index] * (1.0 + drift * dt + volatility * d_w)
    return result


def simulate_gbm_milstein(
    spot: float,
    drift: float,
    volatility: float,
    maturity: float,
    *,
    steps: int,
    paths: int,
    seed: int,
) -> np.ndarray:
    """Simulate GBM with the Milstein discretization."""
    _validate(spot, drift, volatility, maturity, steps, paths)
    rng = np.random.default_rng(seed)
    dt = maturity / steps
    result = np.empty((paths, steps + 1), dtype=float)
    result[:, 0] = spot
    for index in range(steps):
        d_w = np.sqrt(dt) * rng.normal(size=paths)
        result[:, index + 1] = result[:, index] * (
            1.0 + drift * dt + volatility * d_w + 0.5 * volatility**2 * (d_w**2 - dt)
        )
    return result
