"""Deterministic Phase 1 numerical study.

This script reports Monte Carlo error at several sample sizes. It is an educational
diagnostic; it does not use market data and does not establish a trading result.
"""

from __future__ import annotations

import math

import numpy as np


def estimate_mean(sample: np.ndarray) -> tuple[float, float]:
    mean = float(np.mean(sample))
    standard_error = float(np.std(sample, ddof=1) / math.sqrt(sample.size))
    return mean, standard_error


def main() -> None:
    rng = np.random.default_rng(20261228)
    population_mean = 0.0
    population_std = 1.0
    draws = rng.normal(population_mean, population_std, size=100_000)

    print("n,estimate,standard_error,absolute_error")
    for n in (100, 400, 1_600, 6_400, 25_600):
        estimate, standard_error = estimate_mean(draws[:n])
        print(f"{n},{estimate:.8f},{standard_error:.8f},{abs(estimate - population_mean):.8f}")


if __name__ == "__main__":
    main()
