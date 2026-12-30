"""Probability and estimation helpers for the atomic probability notes."""

from __future__ import annotations

import numpy as np


def bernoulli_mle(successes: int, trials: int) -> float:
    """Return the Bernoulli maximum-likelihood estimate k/n."""
    if trials <= 0 or successes < 0 or successes > trials:
        raise ValueError("successes must lie between zero and trials")
    return successes / trials


def sample_covariance(x: np.ndarray, y: np.ndarray) -> float:
    """Return the unbiased covariance using paired observations."""
    left = np.asarray(x, dtype=float)
    right = np.asarray(y, dtype=float)
    if left.shape != right.shape or left.ndim != 1 or left.size < 2:
        raise ValueError("x and y must be equal-length one-dimensional samples")
    return float(np.sum((left - left.mean()) * (right - right.mean())) / (left.size - 1))
