"""Bootstrap uncertainty estimates."""

from __future__ import annotations

import numpy as np

from .estimators import _sample


def bootstrap_mean_interval(
    data: np.ndarray,
    repetitions: int = 2_000,
    confidence: float = 0.95,
    seed: int = 42,
) -> tuple[float, float]:
    """Return a percentile bootstrap interval for the sample mean."""
    sample = _sample(data)
    if repetitions < 100:
        raise ValueError("repetitions must be at least 100")
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between zero and one")

    rng = np.random.default_rng(seed)
    indices = rng.integers(0, sample.size, size=(repetitions, sample.size))
    means = sample[indices].mean(axis=1)
    alpha = (1.0 - confidence) / 2.0
    return float(np.quantile(means, alpha)), float(np.quantile(means, 1.0 - alpha))
