"""Regression tests for bounded Phase 6 risk-engineering primitives."""

from __future__ import annotations

import numpy as np
import pytest

from quantxyz.portfolio import (
    capacity_diagnostics,
    component_risk_contributions,
    covariance_diagnostics,
    deterministic_stress_report,
    diagonal_shrinkage_covariance,
    estimate_factor_exposures,
    factor_risk_attribution,
    portfolio_factor_exposure,
    risk_contribution_fractions,
    sample_covariance,
    turnover,
)


def test_covariance_estimators_and_diagnostics_are_deterministic() -> None:
    returns = np.array([[0.01, 0.02], [0.03, 0.01], [0.02, 0.04]])
    sample = sample_covariance(returns)
    shrunk = diagonal_shrinkage_covariance(returns, intensity=0.5)

    assert sample.shape == (2, 2)
    assert np.allclose(sample, sample.T)
    assert np.allclose(shrunk, shrunk.T)
    assert np.trace(shrunk) == pytest.approx(np.trace(sample))
    diagnostics = covariance_diagnostics(shrunk)
    assert diagnostics["minimum_eigenvalue"] >= 0.0
    assert diagnostics["rank"] == pytest.approx(2.0)


def test_covariance_rejects_invalid_shrinkage() -> None:
    with pytest.raises(ValueError, match="intensity"):
        diagonal_shrinkage_covariance(np.ones((3, 2)), intensity=1.1)


def test_factor_exposure_recovers_synthetic_coefficients() -> None:
    factors = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [-1.0, 2.0]])
    asset_returns = np.column_stack(
        (
            0.5 + 2.0 * factors[:, 0] - factors[:, 1],
            -0.25 + 0.5 * factors[:, 0] + 3.0 * factors[:, 1],
        )
    )
    exposures = estimate_factor_exposures(asset_returns, factors)
    assert exposures.shape == (2, 3)
    assert np.allclose(exposures[0], [0.5, 2.0, -1.0])
    assert np.allclose(exposures[1], [-0.25, 0.5, 3.0])
    assert np.allclose(
        portfolio_factor_exposure(np.array([0.25, 0.75]), exposures),
        exposures.T @ np.array([0.25, 0.75]),
    )


def test_factor_attribution_sums_to_factor_variance() -> None:
    exposure = np.array([1.0, 2.0])
    covariance = np.array([[0.04, 0.01], [0.01, 0.09]])
    report = factor_risk_attribution(exposure, covariance, specific_variance=0.02)
    contributions = np.asarray(report["factor_contributions"], dtype=float)
    assert contributions.sum() == pytest.approx(report["factor_variance"])
    assert report["total_variance"] == pytest.approx(report["factor_variance"] + 0.02)


def test_turnover_and_component_risk() -> None:
    previous = np.array([0.5, 0.5])
    current = np.array([0.8, 0.2])
    assert turnover(previous, current) == pytest.approx(0.3)

    weights = np.array([0.5, 0.5])
    covariance = np.array([[0.04, 0.01], [0.01, 0.09]])
    contributions = component_risk_contributions(weights, covariance)
    assert contributions.sum() == pytest.approx(weights @ covariance @ weights)
    assert risk_contribution_fractions(weights, covariance).sum() == pytest.approx(1.0)


def test_capacity_and_stress_reports_are_reproducible() -> None:
    capacity = capacity_diagnostics(
        np.array([0.6, -0.4]),
        np.array([100_000.0, 50_000.0]),
        10_000.0,
        participation_rate=0.1,
    )
    assert capacity["gross_notional"] == pytest.approx(10_000.0)
    assert capacity["bottleneck_asset_index"] == pytest.approx(1.0)
    assert capacity["maximum_estimated_days"] == pytest.approx(0.8)

    stress = deterministic_stress_report(
        np.array([0.6, 0.4]),
        np.array([[-0.10, 0.00], [0.02, -0.20]]),
        portfolio_value=1_000.0,
    )
    assert stress["worst_loss"] == pytest.approx(68.0)
    assert stress["worst_scenario_index"] == pytest.approx(1.0)
    assert stress["losses"] == pytest.approx([60.0, 68.0])
