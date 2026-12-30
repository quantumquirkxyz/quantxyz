"""Exponential Hawkes self-exciting arrival simulation."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True, slots=True)
class HawkesSimulation:
    """Event times and conditional intensities at those event times."""

    times: np.ndarray
    intensities: np.ndarray
    branching_ratio: float


def simulate_exponential_hawkes(
    baseline: float,
    excitation: float,
    decay: float,
    horizon: float,
    rng: np.random.Generator,
    *,
    max_events: int = 100_000,
) -> HawkesSimulation:
    """Simulate ``λ(t)=μ+Σ α exp(-β(t-ti))`` using Ogata thinning.

    Stationarity requires branching ratio ``excitation / decay < 1``. The
    implementation uses a conservative upper bound and recomputes the current
    intensity after every accepted or rejected candidate.
    """
    if min(baseline, excitation, decay, horizon) <= 0 or max_events < 1:
        raise ValueError("parameters and horizon must be positive")
    ratio = excitation / decay
    if ratio >= 1:
        raise ValueError("branching ratio excitation / decay must be below one")
    events: list[float] = []
    intensities: list[float] = []
    time = 0.0
    intensity = baseline
    while time < horizon and len(events) < max_events:
        candidate_rate = intensity + excitation
        time += float(rng.exponential(1.0 / candidate_rate))
        if time >= horizon:
            break
        decay_sum = float(np.exp(-decay * (time - np.asarray(events))).sum()) if events else 0.0
        intensity = baseline + excitation * decay_sum
        if rng.random() <= intensity / candidate_rate:
            events.append(time)
            intensities.append(intensity)
    return HawkesSimulation(np.asarray(events), np.asarray(intensities), ratio)
