import numpy as np
import pytest

from quantxyz.ml.evaluation_runner import REQUIRED_RUNNER_BASELINES, evaluate_forecasting


def test_runner_executes_baselines_and_diagnostics_without_leakage() -> None:
    time = np.arange(80, dtype=float)
    features = np.column_stack((time / 10.0, np.sin(time / 5.0)))
    target = 0.3 + 0.8 * features[:, 0] + 0.05 * np.sin(time)

    result = evaluate_forecasting(features, target, train_size=50, seed=11)

    assert result.baselines == REQUIRED_RUNNER_BASELINES
    assert set(result.predictions) >= {"null", "linear", "regularized_linear", "nonlinear"}
    assert 0.0 <= result.diagnostics["conformal"] <= 1.0
    assert (
        result.fingerprint
        == evaluate_forecasting(features, target, train_size=50, seed=11).fingerprint
    )


def test_runner_rejects_non_finite_inputs() -> None:
    features = np.ones((10, 1))
    target = np.ones(10)
    features[0, 0] = np.nan
    with pytest.raises(ValueError, match="finite"):
        evaluate_forecasting(features, target, train_size=6)
