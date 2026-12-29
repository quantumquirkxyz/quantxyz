"""Reproducible Monte Carlo estimation utilities."""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np


def monte_carlo_expectation(
    sampler: Callable[[np.random.Generator, int], np.ndarray],
    function: Callable[[np.ndarray], np.ndarray],
    *,
    samples: int,
    seed: int,
) -> dict[str, float]:
    """Estimate an expectation and its Monte Carlo standard error."""
    if samples <= 1:
        raise ValueError("samples must be greater than one")
    rng = np.random.default_rng(seed)
    draws = np.asarray(function(np.asarray(sampler(rng, samples), dtype=float)), dtype=float)
    if draws.ndim != 1 or draws.size != samples or not np.isfinite(draws).all():
        raise ValueError("function output must be a finite vector matching samples")
    return {
        "estimate": float(draws.mean()),
        "standard_error": float(draws.std(ddof=1) / np.sqrt(samples)),
        "samples": float(samples),
    }


def monte_carlo_pi(*, samples: int, seed: int) -> dict[str, float]:
    """Estimate pi by uniform sampling in the unit square."""

    def sampler(rng: np.random.Generator, size: int) -> np.ndarray:
        return rng.uniform(-1.0, 1.0, size=(size, 2))

    def indicator(points: np.ndarray) -> np.ndarray:
        return (np.sum(points**2, axis=1) <= 1.0).astype(float)

    return monte_carlo_expectation(sampler, indicator, samples=samples, seed=seed) | {
        "estimate": monte_carlo_expectation(sampler, indicator, samples=samples, seed=seed)[
            "estimate"
        ]
        * 4.0
    }


def convergence_profile(
    estimator: Callable[[int, int], float],
    sample_sizes: Sequence[int],
    *,
    repetitions: int,
) -> np.ndarray:
    """Return estimates for each sample size and repetition."""
    if repetitions <= 0 or not sample_sizes or any(size <= 0 for size in sample_sizes):
        raise ValueError("sample sizes and repetitions must be positive")
    values = np.empty((len(sample_sizes), repetitions), dtype=float)
    for row, size in enumerate(sample_sizes):
        for repetition in range(repetitions):
            values[row, repetition] = estimator(size, repetition)
    return values
