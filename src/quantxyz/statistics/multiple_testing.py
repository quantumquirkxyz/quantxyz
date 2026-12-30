"""False-discovery-rate control for a finite list of p-values."""

from __future__ import annotations

import numpy as np


def benjamini_hochberg(p_values: np.ndarray, level: float = 0.05) -> np.ndarray:
    """Return hypotheses rejected by the step-up BH procedure."""
    p = np.asarray(p_values, dtype=float)
    if p.ndim != 1 or np.any((p < 0.0) | (p > 1.0)) or not 0.0 < level < 1.0:
        raise ValueError("p-values and level must be within (0, 1)")
    order = np.argsort(p)
    thresholds = level * (np.arange(p.size) + 1) / p.size
    passing = p[order] <= thresholds
    rejected = np.zeros(p.size, dtype=bool)
    if np.any(passing):
        rejected[order[: np.flatnonzero(passing)[-1] + 1]] = True
    return rejected
