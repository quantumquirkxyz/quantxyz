"""Small, model-agnostic calibration diagnostics.

These metrics quantify fit error only.  They do not establish that a model is
identified, arbitrage-free, stable out of sample, or economically useful.
"""

from __future__ import annotations

import numpy as np


def calibration_diagnostics(observed: np.ndarray, fitted: np.ndarray) -> dict[str, float]:
    """Return residual, absolute-error, and relative-error summaries.

    ``observed`` and ``fitted`` must be finite, equal-length vectors. Relative
    errors are calculated only on non-zero observations; the count is exposed
    so a caller can detect a sparse denominator.
    """
    actual = np.asarray(observed, dtype=float)
    prediction = np.asarray(fitted, dtype=float)
    if actual.ndim != 1 or prediction.ndim != 1 or actual.size != prediction.size or actual.size == 0:
        raise ValueError("observed and fitted must be non-empty equal-length vectors")
    if not np.isfinite(actual).all() or not np.isfinite(prediction).all():
        raise ValueError("observed and fitted must contain only finite values")
    residual = prediction - actual
    nonzero = actual != 0.0
    relative = np.abs(residual[nonzero] / actual[nonzero])
    return {
        "count": float(actual.size),
        "mean_error": float(residual.mean()),
        "mae": float(np.abs(residual).mean()),
        "rmse": float(np.sqrt(np.mean(residual**2))),
        "max_absolute_error": float(np.abs(residual).max()),
        "relative_mae": float(relative.mean()) if relative.size else float("nan"),
        "relative_observation_count": float(relative.size),
    }
