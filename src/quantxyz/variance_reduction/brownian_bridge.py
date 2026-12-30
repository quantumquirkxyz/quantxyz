"""Brownian-bridge barrier probabilities and multilevel estimators."""

from __future__ import annotations

import numpy as np


def lower_barrier_crossing_probability(
    start: float, end: float, barrier: float, volatility: float, time_step: float
) -> float:
    """Return the conditional probability a GBM log path crosses a lower barrier."""
    if min(start, end, barrier, volatility, time_step) <= 0:
        raise ValueError("prices, barrier, volatility, and time step must be positive")
    if start <= barrier or end <= barrier:
        return 1.0
    exponent = -2.0 * np.log(start / barrier) * np.log(end / barrier) / (volatility**2 * time_step)
    return float(np.clip(np.exp(exponent), 0.0, 1.0))


def mlmc_telescoping_estimate(level_payoffs: tuple[np.ndarray, ...]) -> float:
    """Estimate ``E[P_L]`` from means of ``P_0`` and coupled differences."""
    if not level_payoffs or any(np.asarray(level).ndim != 1 for level in level_payoffs):
        raise ValueError("level payoffs must be non-empty vectors")
    if any(not np.isfinite(level).all() for level in level_payoffs):
        raise ValueError("level payoffs must be finite")
    return float(sum(np.asarray(level).mean() for level in level_payoffs))
