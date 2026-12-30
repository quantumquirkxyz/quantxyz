"""Diagnostics for comparing simulated SDE discretizations."""

from __future__ import annotations

import numpy as np


def root_mean_square_error(approximation: np.ndarray, reference: np.ndarray) -> float:
    """Return the root mean square difference after shape validation."""
    estimate = np.asarray(approximation, dtype=float)
    truth = np.asarray(reference, dtype=float)
    if estimate.shape != truth.shape or estimate.size == 0:
        raise ValueError("approximation and reference must have the same non-empty shape")
    return float(np.sqrt(np.mean((estimate - truth) ** 2)))


def loglog_convergence_slope(step_sizes: np.ndarray, errors: np.ndarray) -> float:
    """Estimate the power-law slope in ``error ≈ C * step_size**p``."""
    steps = np.asarray(step_sizes, dtype=float)
    values = np.asarray(errors, dtype=float)
    if steps.shape != values.shape or steps.size < 2 or np.any(steps <= 0) or np.any(values <= 0):
        raise ValueError("step sizes and errors must be positive arrays of equal length")
    return float(np.polyfit(np.log(steps), np.log(values), deg=1)[0])
