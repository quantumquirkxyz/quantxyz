"""Jump-process primitives for computational finance and microstructure."""

from __future__ import annotations

from math import exp, sqrt

import numpy as np


def poisson_count(rate: float, horizon: float, rng: np.random.Generator) -> int:
    """Draw the number of Poisson arrivals over a time horizon."""
    if rate < 0 or horizon < 0 or not np.isfinite(rate + horizon):
        raise ValueError("rate and horizon must be finite and non-negative")
    return int(rng.poisson(rate * horizon))


def compound_poisson_sum(
    rate: float,
    horizon: float,
    jump_mean: float,
    jump_std: float,
    rng: np.random.Generator,
) -> float:
    """Return the sum of Gaussian marks arriving in a Poisson process."""
    if jump_std < 0 or not np.isfinite(jump_mean + jump_std):
        raise ValueError("jump mean must be finite and jump standard deviation non-negative")
    count = poisson_count(rate, horizon, rng)
    return float(rng.normal(jump_mean, jump_std, size=count).sum())


def merton_terminal_price(
    spot: float,
    rate: float,
    diffusion_volatility: float,
    jump_intensity: float,
    jump_mean: float,
    jump_volatility: float,
    horizon: float,
    rng: np.random.Generator,
) -> float:
    """Simulate one Merton jump-diffusion terminal price.

    The drift is compensated by ``jump_intensity * (E[J]-1)`` so the process
    has risk-neutral expected growth ``exp(rate * horizon)``.
    """
    if spot <= 0 or diffusion_volatility < 0 or jump_volatility < 0 or horizon < 0:
        raise ValueError("spot must be positive and volatilities/horizon non-negative")
    if jump_intensity < 0 or not np.isfinite(rate + jump_mean):
        raise ValueError("jump intensity must be non-negative and inputs finite")
    count = poisson_count(jump_intensity, horizon, rng)
    jump_log_sum = float(rng.normal(jump_mean, jump_volatility, size=count).sum())
    expected_jump = exp(jump_mean + 0.5 * jump_volatility**2) - 1.0
    drift = rate - jump_intensity * expected_jump - 0.5 * diffusion_volatility**2
    diffusion = diffusion_volatility * sqrt(horizon) * float(rng.normal())
    return float(spot * exp(drift * horizon + diffusion + jump_log_sum))


def kou_jump(
    count: int,
    probability_up: float,
    up_rate: float,
    down_rate: float,
    rng: np.random.Generator,
) -> np.ndarray:
    """Draw Kou double-exponential log jumps."""
    if count < 0 or not 0 <= probability_up <= 1 or min(up_rate, down_rate) <= 0:
        raise ValueError("invalid count, probability, or exponential rate")
    signs = rng.random(count) < probability_up
    magnitudes = np.where(
        signs,
        rng.exponential(1.0 / up_rate, size=count),
        -rng.exponential(1.0 / down_rate, size=count),
    )
    return np.asarray(magnitudes, dtype=float)
