import numpy as np
import pytest

from quantxyz.stochastic import (
    constant_density,
    market_price_of_risk,
    ou_sample,
    ou_transition,
)


def test_ou_transition_matches_closed_form_numbers() -> None:
    mean, variance = ou_transition(1.0, 2.0, 0.5, 0.3, 2.0)
    assert mean == pytest.approx(1.6321205588)
    assert variance == pytest.approx(0.0778198245)
    assert ou_sample(1.0, 2.0, 0.5, 0.3, 2.0, 0.0) == pytest.approx(mean)


def test_market_price_and_density_are_deterministic() -> None:
    risk_price = market_price_of_risk(0.08, 0.03, 0.2)
    assert risk_price == pytest.approx(0.25)
    assert constant_density(0.0, 1.0, risk_price) == pytest.approx(np.exp(-0.5 * 0.25**2))


def test_stochastic_expansion_rejects_invalid_parameters() -> None:
    with pytest.raises(ValueError):
        market_price_of_risk(0.1, 0.03, 0.0)
    with pytest.raises(ValueError):
        ou_transition(1.0, 2.0, 0.0, 0.3, 1.0)
