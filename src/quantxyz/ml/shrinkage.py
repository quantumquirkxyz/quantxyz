"""Covariance shrinkage estimators for noisy financial samples."""

from __future__ import annotations

import numpy as np


def diagonal_shrinkage(sample_covariance: np.ndarray, intensity: float) -> np.ndarray:
    """Shrink a covariance matrix toward its diagonal target.

    ``Sigma_hat = (1-alpha) S + alpha diag(S)`` for ``alpha`` in ``[0,1]``.
    """
    covariance = np.asarray(sample_covariance, dtype=float)
    if covariance.ndim != 2 or covariance.shape[0] != covariance.shape[1]:
        raise ValueError("sample_covariance must be square")
    if not 0 <= intensity <= 1 or not np.allclose(covariance, covariance.T):
        raise ValueError("intensity must lie in [0,1] and covariance must be symmetric")
    return (1.0 - intensity) * covariance + intensity * np.diag(np.diag(covariance))
