"""Small exposure and credit-valuation-adjustment building blocks."""

from __future__ import annotations

import numpy as np


def expected_exposure(mark_to_market_paths: np.ndarray) -> np.ndarray:
    """Return ``E[max(V_t,0)]`` across simulated paths."""
    values = np.asarray(mark_to_market_paths, dtype=float)
    if values.ndim != 2 or not values.size or not np.isfinite(values).all():
        raise ValueError("mark_to_market_paths must be a finite path-by-time matrix")
    return np.maximum(values, 0.0).mean(axis=0)


def potential_future_exposure(
    mark_to_market_paths: np.ndarray, confidence: float = 0.95
) -> np.ndarray:
    """Return the positive exposure quantile at each future time."""
    if not 0 < confidence < 1:
        raise ValueError("confidence must lie strictly between zero and one")
    values = np.asarray(mark_to_market_paths, dtype=float)
    if values.ndim != 2 or not np.isfinite(values).all():
        raise ValueError("mark_to_market_paths must be a finite matrix")
    return np.quantile(np.maximum(values, 0.0), confidence, axis=0)


def cva_from_exposure(
    expected_exposure_values: np.ndarray,
    discount_factors: np.ndarray,
    default_probability_increments: np.ndarray,
    recovery_rate: float,
) -> float:
    """Compute unilateral CVA as discounted expected loss of exposure."""
    exposure = np.asarray(expected_exposure_values, dtype=float)
    discount = np.asarray(discount_factors, dtype=float)
    increments = np.asarray(default_probability_increments, dtype=float)
    if exposure.ndim != 1 or discount.shape != exposure.shape or increments.shape != exposure.shape:
        raise ValueError("exposure, discount factors, and default increments must align")
    if (
        not np.isfinite(exposure).all()
        or not np.isfinite(discount).all()
        or not np.isfinite(increments).all()
    ):
        raise ValueError("XVA inputs must be finite")
    if np.any(exposure < 0) or np.any(discount < 0) or np.any(increments < 0):
        raise ValueError("XVA inputs must be non-negative")
    if not 0 <= recovery_rate <= 1:
        raise ValueError("recovery rate must lie in [0, 1]")
    return float((1.0 - recovery_rate) * np.sum(exposure * discount * increments))
