"""Gatheral-style raw SVI slice and a deterministic least-squares calibrator."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.optimize import least_squares


@dataclass(frozen=True, slots=True)
class SVIParameters:
    """Parameters for ``w(k) = a + b( rho(k-m) + sqrt((k-m)^2 + sigma^2) )``."""

    a: float
    b: float
    rho: float
    m: float
    sigma: float

    def total_variance(self, log_moneyness: float | np.ndarray) -> float | np.ndarray:
        """Evaluate total variance at log-moneyness ``k=log(K/F)``."""
        k = np.asarray(log_moneyness, dtype=float)
        value = self.a + self.b * (
            self.rho * (k - self.m) + np.sqrt((k - self.m) ** 2 + self.sigma**2)
        )
        if np.ndim(log_moneyness) == 0:
            return float(value)
        return value


def calibrate_raw_svi(
    log_moneyness: np.ndarray,
    total_variance: np.ndarray,
    initial: SVIParameters,
) -> SVIParameters:
    """Fit one SVI slice by bounded nonlinear least squares.

    This routine fits observed total variance only.  It does not prove
    butterfly or calendar arbitrage-freedom; callers must run diagnostics.
    """
    k = np.asarray(log_moneyness, dtype=float)
    observed = np.asarray(total_variance, dtype=float)
    if k.ndim != 1 or observed.ndim != 1 or k.size != observed.size or k.size < 5:
        raise ValueError("inputs must be equal one-dimensional arrays with at least five points")
    if not np.isfinite(k).all() or not np.isfinite(observed).all() or (observed < 0).any():
        raise ValueError("inputs must be finite and total variance must be non-negative")

    def residual(values: np.ndarray) -> np.ndarray:
        params = SVIParameters(*map(float, values))
        return np.asarray(params.total_variance(k), dtype=float) - observed

    result = least_squares(
        residual,
        np.array([initial.a, initial.b, initial.rho, initial.m, initial.sigma]),
        bounds=(
            [-np.inf, 0.0, -0.999999, -np.inf, 1e-12],
            [np.inf, np.inf, 0.999999, np.inf, np.inf],
        ),
    )
    if not result.success:
        raise RuntimeError(f"SVI calibration failed: {result.message}")
    return SVIParameters(*map(float, result.x))
