"""Threshold exceedance summaries for exploratory tail analysis."""

from __future__ import annotations

import numpy as np


def exceedances(losses: np.ndarray, threshold: float) -> np.ndarray:
    """Return losses strictly above a declared threshold."""
    values = np.asarray(losses, dtype=float)
    if values.ndim != 1:
        raise ValueError("losses must be one-dimensional")
    return values[values > threshold]
