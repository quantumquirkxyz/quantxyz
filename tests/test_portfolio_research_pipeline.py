"""Tests for the bounded integrated portfolio research pipeline."""

from __future__ import annotations

import numpy as np
import pytest

from quantxyz.portfolio.research_pipeline import (
    net_pnl,
    optimize_long_only_weights,
    regularized_covariance,
    risk_report,
    run_portfolio_research,
    simple_returns,
    stress_report,
    turnover,
)


def _prices() -> np.ndarray:
    return np.array(
        [
            [100.0, 100.0, 100.0],
            [101.0, 99.0, 100.5],
            [102.0, 100.0, 101.0],
            [101.5, 101.0, 101.5],
            [103.0, 100.5, 102.0],
            [104.0, 102.0, 102.5],
        ]
    )


def test_pipeline_is_deterministic_and_emits_chain_evidence() -> None:
    stress = np.array([[-0.10, -0.05, 0.02], [0.03, -0.12, -0.08]])
    first = run_portfolio_research(
        _prices(), stress_returns=stress, transaction_cost=0.001, initial_value=10_000.0
    )
    second = run_portfolio_research(
        _prices(), stress_returns=stress, transaction_cost=0.001, initial_value=10_000.0
    )

    assert first.fingerprint == second.fingerprint
    assert first.input_hash == second.input_hash
    assert np.all(first.weights >= 0.0)
    assert first.weights.sum() == pytest.approx(1.0)
    assert first.covariance.shape == (3, 3)
    assert first.pnl.shape == (5,)
    assert first.transaction_cost_paid >= 0.0
    assert all(first.invariants.values())
    assert first.stress["worst_scenario_index"] in (0, 1)


def test_returns_covariance_optimizer_and_costs_have_expected_properties() -> None:
    returns = simple_returns(_prices())
    covariance = regularized_covariance(returns, ridge=1e-6)
    weights = optimize_long_only_weights(returns.mean(axis=0), covariance)
    assert returns.shape == (5, 3)
    assert np.allclose(covariance, covariance.T)
    assert np.linalg.eigvalsh(covariance)[0] > 0.0
    assert weights.sum() == pytest.approx(1.0)
    assert np.all(weights >= 0.0)
    assert turnover(np.array([1.0, 0.0, 0.0]), weights) <= 1.0

    pnl, cost = net_pnl(
        returns,
        weights,
        initial_value=1_000.0,
        transaction_cost=0.002,
        previous_weights=np.array([1.0, 0.0, 0.0]),
    )
    expected_cost = 1_000.0 * 0.002 * turnover(np.array([1.0, 0.0, 0.0]), weights)
    assert cost == pytest.approx(expected_cost)
    assert pnl[0] == pytest.approx(1_000.0 * (returns[0] @ weights) - cost)


def test_risk_and_stress_reports_are_deterministic() -> None:
    pnl = np.array([1.0, -2.0, 0.5, -0.25])
    report = risk_report(pnl, initial_value=100.0, confidence=0.75)
    stress = stress_report(
        np.array([0.5, 0.5]), np.array([[-0.1, 0.0], [0.0, -0.2]]), portfolio_value=100.0
    )
    assert report["ending_equity"] == pytest.approx(99.25)
    assert report["max_drawdown"] >= 0.0
    assert report["historical_expected_shortfall"] >= report["historical_var"]
    assert stress["scenario_pnl"].tolist() == pytest.approx([-5.0, -10.0])
    assert stress["worst_scenario_index"] == 1


def test_stress_losses_are_non_negative_when_all_scenarios_gain() -> None:
    stress = stress_report(np.array([0.5, 0.5]), np.array([[0.1, 0.1]]), portfolio_value=100.0)
    assert stress["scenario_pnl"].tolist() == pytest.approx([10.0])
    assert stress["losses"].tolist() == pytest.approx([0.0])
    assert stress["worst_loss"] == pytest.approx(0.0)


@pytest.mark.parametrize(
    "prices",
    [np.array([[1.0, 2.0], [1.0, np.nan]]), np.array([[1.0, 2.0], [0.0, 2.0]])],
)
def test_pipeline_rejects_invalid_prices(prices: np.ndarray) -> None:
    with pytest.raises(ValueError):
        run_portfolio_research(prices, stress_returns=np.zeros((1, 2)))


def test_pipeline_rejects_mismatched_stress_assets() -> None:
    with pytest.raises(ValueError, match="columns"):
        run_portfolio_research(_prices(), stress_returns=np.zeros((2, 2)))


def test_research_evidence_rejects_mutation_of_exposed_state() -> None:
    evidence = run_portfolio_research(
        _prices(), stress_returns=np.zeros((2, 3)), transaction_cost=0.001
    )
    with pytest.raises(ValueError):
        evidence.weights[0] = 0.0
    detached_risk = evidence.risk
    detached_risk["historical_var"] = 0.0  # type: ignore[index]
    assert evidence.risk["historical_var"] != 0.0
    with pytest.raises(ValueError):
        evidence.stress["scenario_pnl"][0] = 0.0  # type: ignore[index]
    detached = evidence.weights
    detached.setflags(write=True)
    detached[0] = 0.0
    assert evidence.weights[0] != 0.0
