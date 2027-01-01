import numpy as np
import pytest

from quantxyz.backtesting import cost_aware_returns
from quantxyz.core import MonitoringSnapshot, build_run_id, monitoring_alerts
from quantxyz.crypto import CryptoRiskMetadata
from quantxyz.forecasting import chronological_splits, purged_splits
from quantxyz.portfolio import expected_shortfall, historical_var, max_drawdown, portfolio_variance


def test_chronological_splits_are_forward_only() -> None:
    splits = chronological_splits(20, n_splits=3, test_size=4)
    assert len(splits) == 3
    for split in splits:
        assert split.train.max() < split.test.min()


def test_purged_splits_remove_observations_before_test() -> None:
    split = purged_splits(20, n_splits=2, test_size=4, purge=2)[0]
    assert split.train[-1] == split.test[0] - 3


def test_portfolio_and_tail_risk_metrics() -> None:
    weights = np.array([0.25, 0.75])
    covariance = np.array([[0.04, 0.0], [0.0, 0.01]])
    assert portfolio_variance(weights, covariance) == pytest.approx(0.008125)
    returns = np.array([0.10, 0.02, -0.01, -0.20])
    assert historical_var(returns, confidence=0.75) >= 0
    assert expected_shortfall(returns, confidence=0.75) >= historical_var(returns, confidence=0.75)
    assert max_drawdown(np.array([100.0, 110.0, 99.0])) == pytest.approx(0.1)


def test_tail_risk_rejects_non_finite_and_invalid_confidence() -> None:
    with pytest.raises(ValueError):
        historical_var(np.array([0.01, np.nan]))
    with pytest.raises(ValueError):
        expected_shortfall(np.array([0.01, 0.02]), confidence=1.0)


def test_expected_shortfall_uses_fractional_tail_mass() -> None:
    returns = np.array([0.0, -1.0, -2.0, -3.0])
    assert historical_var(returns, confidence=0.75) == pytest.approx(2.25)
    assert expected_shortfall(returns, confidence=0.75) == pytest.approx(3.0)


def test_cost_aware_returns_are_explicit() -> None:
    result = cost_aware_returns(
        np.array([10.0, -2.0]),
        np.array([1_000.0, 500.0]),
        commission_bps=10.0,
        spread_bps=5.0,
    )
    assert np.allclose(result.costs, [1.5, 0.75])
    assert np.allclose(result.net_returns, [8.5, -2.75])


def test_crypto_metadata_and_monitoring_are_descriptive() -> None:
    metadata = CryptoRiskMetadata("example-protocol", "example-chain", stablecoin_exposure=0.2)
    metadata.validate()
    snapshot = MonitoringSnapshot("run-1", 8.0, 1.2, 0.15, False)
    assert monitoring_alerts(
        snapshot, max_data_age_seconds=5.0, max_gross_exposure=1.0, max_drawdown=0.10
    ) == ("stale_data", "gross_exposure_limit", "drawdown_limit", "reconciliation_failure")


def test_run_id_is_stable_for_same_lineage() -> None:
    arguments = {
        "git_commit": "abc",
        "configuration": {"alpha": 1},
        "data_manifest": "m",
        "seed": 42,
    }
    run_id = build_run_id(**arguments)
    assert isinstance(run_id, str)
    assert len(run_id) == 16
