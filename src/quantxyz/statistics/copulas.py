"""Small dependence diagnostics; not a replacement for copula calibration."""

from __future__ import annotations

import numpy as np


def empirical_pseudo_observations(values: np.ndarray) -> np.ndarray:
    """Map each column to ranks in (0, 1), preserving row order."""
    array = np.asarray(values, dtype=float)
    if array.ndim != 2 or array.shape[0] < 2:
        raise ValueError("values must be a two-dimensional sample")
    ranks = np.empty_like(array)
    for column in range(array.shape[1]):
        order = np.argsort(array[:, column], kind="mergesort")
        ranks[order, column] = (np.arange(array.shape[0]) + 1) / (array.shape[0] + 1)
    return ranks
