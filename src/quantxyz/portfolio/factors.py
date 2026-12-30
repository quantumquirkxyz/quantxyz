"""Factor exposure and variance attribution primitives."""

from __future__ import annotations

import numpy as np


def _finite_matrix(values: np.ndarray, name: str) -> np.ndarray:
    matrix = np.asarray(values, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] == 0 or matrix.shape[1] == 0:
        raise ValueError(f"{name} must be a non-empty two-dimensional matrix")
    if not np.isfinite(matrix).all():
        raise ValueError(f"{name} must contain only finite values")
    return matrix


def estimate_factor_exposures(
    asset_returns: np.ndarray,
    factor_returns: np.ndarray,
    *,
    include_intercept: bool = True,
) -> np.ndarray:
    """Estimate one OLS exposure vector per asset."""
    assets = _finite_matrix(asset_returns, "asset_returns")
    factors = _finite_matrix(factor_returns, "factor_returns")
    if assets.shape[0] != factors.shape[0]:
        raise ValueError("asset_returns and factor_returns need equal observations")
    design = np.column_stack((np.ones(factors.shape[0]), factors)) if include_intercept else factors
    coefficients, _, _, _ = np.linalg.lstsq(design, assets, rcond=None)
    return np.asarray(coefficients.T, dtype=float)


def portfolio_factor_exposure(weights: np.ndarray, exposures: np.ndarray) -> np.ndarray:
    """Aggregate asset-level factor exposures using portfolio weights."""
    values = np.asarray(weights, dtype=float)
    matrix = _finite_matrix(exposures, "exposures")
    if values.ndim != 1 or values.size != matrix.shape[0] or not np.isfinite(values).all():
        raise ValueError("weights must be a finite vector matching exposure rows")
    return np.asarray(values @ matrix, dtype=float)


def factor_variance_contributions(
    exposure: np.ndarray,
    factor_covariance: np.ndarray,
) -> np.ndarray:
    """Return signed factor contributions b_i times (Sigma b)_i."""
    beta = np.asarray(exposure, dtype=float)
    covariance = np.asarray(factor_covariance, dtype=float)
    if beta.ndim != 1 or not np.isfinite(beta).all():
        raise ValueError("exposure must be a finite vector")
    if covariance.shape != (beta.size, beta.size) or not np.isfinite(covariance).all():
        raise ValueError("factor_covariance must match exposure dimensions")
    if not np.allclose(covariance, covariance.T):
        raise ValueError("factor_covariance must be symmetric")
    return beta * (covariance @ beta)


def factor_risk_attribution(
    exposure: np.ndarray,
    factor_covariance: np.ndarray,
    *,
    specific_variance: float = 0.0,
) -> dict[str, float | list[float]]:
    """Return factor and specific variance components."""
    if specific_variance < 0.0 or not np.isfinite(specific_variance):
        raise ValueError("specific_variance must be finite and non-negative")
    contributions = factor_variance_contributions(exposure, factor_covariance)
    factor_total = float(contributions.sum())
    total = factor_total + float(specific_variance)
    return {
        "factor_variance": factor_total,
        "specific_variance": float(specific_variance),
        "total_variance": total,
        "factor_contributions": contributions.tolist(),
    }
