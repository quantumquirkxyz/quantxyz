import numpy as np
import pytest

from quantxyz.data_engineering import point_in_time
from quantxyz.data_engineering.provenance import sha256_bytes
from quantxyz.econometrics.stationarity import ar1_forecast, first_difference
from quantxyz.econometrics.volatility import garch11_variance
from quantxyz.math.decompositions import covariance_quadratic_form, finite_difference_gradient
from quantxyz.ml.labeling import triple_barrier_label
from quantxyz.ml.regularization import brier_score, ridge_scalar
from quantxyz.portfolio.risk_metrics import annualized_sharpe, risk_contributions
from quantxyz.statistics.probability import bernoulli_mle, sample_covariance


def test_math_and_statistics_primitives() -> None:
    assert covariance_quadratic_form([0.5, 0.5], [[0.04, 0.0], [0.0, 0.01]]) == pytest.approx(
        0.0125
    )
    gradient = finite_difference_gradient(lambda x: float(x[0] ** 2), [3.0])
    assert gradient[0] == pytest.approx(6.0, rel=1e-5)
    assert bernoulli_mle(7, 10) == pytest.approx(0.7)
    assert sample_covariance(np.array([1.0, 2.0]), np.array([2.0, 4.0])) == pytest.approx(1.0)


def test_econometrics_and_machine_learning_primitives() -> None:
    assert np.allclose(first_difference(np.array([100.0, 101.0, 99.0])), [1.0, -2.0])
    assert ar1_forecast(2.0, 0.8) == pytest.approx(1.6)
    assert garch11_variance(0.01, 0.1, 0.8, 0.2, 0.2) == pytest.approx(0.174)
    assert ridge_scalar(2.0, 4.0, 1.0) == pytest.approx(1.6)
    assert brier_score([0.8, 0.2], [1.0, 0.0]) == pytest.approx(0.04)
    assert triple_barrier_label(np.array([0.0, 0.01, 0.03]), 0.02, -0.02) == 1


def test_portfolio_and_provenance_contracts() -> None:
    contributions = risk_contributions(np.array([0.5, 0.5]), np.diag([0.04, 0.01]))
    assert contributions.sum() == pytest.approx(np.sqrt(0.0125))
    assert annualized_sharpe(0.01, 0.1, periods=1) == pytest.approx(0.1)
    point_in_time.validate_interval(10, 11, 12)
    with pytest.raises(ValueError, match="after"):
        point_in_time.validate_feature_timestamp(11, 10)
    assert len(sha256_bytes(b"quant")) == 64
