"""A deterministic inverse-volatility allocation primitive."""

from __future__ import annotations

import numpy as np


def inverse_volatility_weights(volatility: np.ndarray) -> np.ndarray:
    """Allocate inversely to positive marginal volatilities and normalize."""
    sigma = np.asarray(volatility, dtype=float)
    if sigma.ndim != 1 or sigma.size == 0 or np.any(sigma <= 0.0):
        raise ValueError("volatility must be a non-empty positive vector")
    inverse = 1.0 / sigma
    return inverse / inverse.sum()
