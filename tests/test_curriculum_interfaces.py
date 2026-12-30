import numpy as np
import pytest

from quantxyz.backtesting import net_return
from quantxyz.crypto import ProtocolRisk, validate_protocol_risk
from quantxyz.forecasting import assert_no_future_features, chronological_split
from quantxyz.portfolio import portfolio_variance, validate_long_only_weights


def test_chronological_split_does_not_shuffle() -> None:
    train, validation, test = chronological_split(np.arange(10))
    assert train[-1] < validation[0] < test[0]


def test_future_features_are_rejected() -> None:
    with pytest.raises(ValueError, match="future"):
        assert_no_future_features(np.array([2]), np.array([1]))


def test_long_only_portfolio_variance() -> None:
    weights = np.array([0.25, 0.75])
    validate_long_only_weights(weights)
    assert portfolio_variance(weights, np.eye(2)) == pytest.approx(0.625)


def test_cost_accounting() -> None:
    assert net_return(0.01, 2.0, 0.001) == pytest.approx(0.008)


def test_protocol_risk_requires_documentation() -> None:
    risk = ProtocolRisk("exchange custody", "price feed", "", "not applicable", "finality")
    with pytest.raises(ValueError, match="smart_contract"):
        validate_protocol_risk(risk)
