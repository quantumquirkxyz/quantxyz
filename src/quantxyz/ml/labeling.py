"""Leakage-aware labels for ordered return paths."""

from __future__ import annotations

import numpy as np


def triple_barrier_label(path: np.ndarray, upper: float, lower: float = 0.0) -> int:
    """Return 1, -1, or 0 according to the first barrier touched."""
    values = np.asarray(path, dtype=float)
    if values.ndim != 1 or values.size == 0 or upper <= 0 or lower >= 0:
        raise ValueError("path and barriers are invalid")
    for value in values:
        if value >= upper:
            return 1
        if value <= lower:
            return -1
    return 0
