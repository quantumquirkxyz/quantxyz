"""Basic estimators used in Phase 1 experiments."""

from __future__ import annotations

import numpy as np


def _sample(data: np.ndarray) -> np.ndarray:
    sample = np.asarray(data, dtype=float)
    if sample.ndim != 1 or sample.size == 0:
        raise ValueError("data must be a non-empty one-dimensional array")
    if not np.isfinite(sample).all():
        raise ValueError("data must contain only finite values")
    return sample


def sample_mean(data: np.ndarray) -> float:
    """Return the arithmetic sample mean."""
    return float(np.mean(_sample(data)))


def sample_variance(data: np.ndarray, ddof: int = 1) -> float:
    """Return the unbiased sample variance by default."""
    sample = _sample(data)
    if ddof < 0 or ddof >= sample.size:
        raise ValueError("ddof must satisfy 0 <= ddof < len(data)")
    return float(np.var(sample, ddof=ddof))


def empirical_cdf(data: np.ndarray, points: np.ndarray) -> np.ndarray:
    """Evaluate the empirical CDF at each point."""
    sample = np.sort(_sample(data))
    values = np.asarray(points, dtype=float)
    if values.ndim != 1 or not np.isfinite(values).all():
        raise ValueError("points must be a finite one-dimensional array")
    return np.searchsorted(sample, values, side="right") / sample.size
