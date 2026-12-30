"""Fractional Brownian motion and rough-volatility building blocks."""

from __future__ import annotations

import numpy as np


def fbm_covariance(s: float, t: float, hurst: float) -> float:
    """Return Cov(W^H_s, W^H_t) for times in [0, infinity)."""
    if not 0.0 < hurst < 1.0 or min(s, t) < 0.0:
        raise ValueError("times must be non-negative and H must lie in (0, 1)")
    return 0.5 * (s ** (2 * hurst) + t ** (2 * hurst) - abs(t - s) ** (2 * hurst))


def simulate_fractional_brownian(
    n_steps: int, horizon: float, hurst: float, seed: int = 0
) -> tuple[np.ndarray, np.ndarray]:
    """Simulate fBM on an equally spaced grid using exact covariance Cholesky."""
    if n_steps < 1 or horizon <= 0.0 or not 0.0 < hurst < 1.0:
        raise ValueError("n_steps and horizon must be positive and H must lie in (0, 1)")
    times = np.linspace(0.0, horizon, n_steps + 1)
    covariance = np.array(
        [[fbm_covariance(s, t, hurst) for t in times[1:]] for s in times[1:]],
        dtype=float,
    )
    covariance += np.eye(n_steps) * 1e-12
    rng = np.random.default_rng(seed)
    path = np.concatenate(([0.0], np.linalg.cholesky(covariance) @ rng.standard_normal(n_steps)))
    return times, path


def estimate_hurst(path: np.ndarray, max_lag: int = 8) -> float:
    """Estimate H from the log-log slope of mean absolute increments."""
    values = np.asarray(path, dtype=float)
    if values.ndim != 1 or len(values) < max_lag + 2 or max_lag < 2:
        raise ValueError("path must be one-dimensional and longer than max_lag")
    lags = np.arange(1, max_lag + 1)
    moments = np.array([np.mean(np.abs(values[lag:] - values[:-lag])) for lag in lags])
    slope, _ = np.polyfit(np.log(lags), np.log(moments), 1)
    return float(np.clip(slope, 0.0, 1.0))


def rough_bergomi_variance(
    gaussian_path: np.ndarray,
    variance0: float,
    hurst: float,
    eta: float,
    xi: float = 0.0,
) -> np.ndarray:
    """Map a Gaussian Volterra proxy to a positive rough-Bergomi variance path."""
    if variance0 <= 0.0 or eta < 0.0 or not 0.0 < hurst < 1.0:
        raise ValueError("variance0 must be positive, eta non-negative, and H in (0, 1)")
    values = np.asarray(gaussian_path, dtype=float)
    if values.ndim != 1 or not np.isfinite(values).all():
        raise ValueError("gaussian_path must be a finite vector")
    centered = values - values[0]
    return variance0 * np.exp(eta * centered - 0.5 * eta**2 * np.maximum(xi, 0.0))
