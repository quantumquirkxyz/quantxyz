import numpy as np
import pandas as pd
import pytest

from quantxyz.features import lag_features, rolling_features
from quantxyz.forecasting import (
    LastValueBaseline,
    LinearRegressionBaseline,
    chronological_evaluate,
    directional_accuracy,
    forward_return_target,
    mean_absolute_error,
)


def _series_frame() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "timestamp": pd.date_range("2024-01-01", periods=8, freq="h", tz="UTC"),
            "price": np.arange(10.0, 18.0),
            "signal": np.arange(1.0, 9.0),
        }
    )


def test_lag_features_use_only_prior_rows() -> None:
    result = lag_features(_series_frame(), ["signal"], lags=(1, 2))
    assert result.loc[2, "signal_lag_1"] == pytest.approx(2.0)
    assert result.loc[2, "signal_lag_2"] == pytest.approx(1.0)
    assert pd.isna(result.loc[0, "signal_lag_1"])


def test_rolling_features_exclude_current_observation() -> None:
    result = rolling_features(_series_frame(), ["signal"], windows=(2,))
    assert result.loc[2, "signal_rolling_mean_2"] == pytest.approx(1.5)
    assert result.loc[2, "signal_rolling_std_2"] == pytest.approx(np.sqrt(0.5))


def test_forward_return_target_preserves_information_boundary() -> None:
    result = forward_return_target(_series_frame(), horizon=2)
    assert result.loc[0, "target"] == pytest.approx(0.2)
    assert result.loc[0, "feature_time"] < result.loc[0, "target_time"]
    assert len(result) == 6


def test_deterministic_baselines_and_metrics() -> None:
    y = np.array([1.0, 2.0, 3.0, 4.0])
    last = LastValueBaseline().fit(y[:3])
    assert np.allclose(last.predict(2), [3.0, 3.0])
    linear = LinearRegressionBaseline().fit(np.arange(4.0).reshape(-1, 1), y)
    assert np.allclose(linear.predict([[4.0]]), [5.0])
    assert mean_absolute_error([1.0, 2.0], [1.5, 1.0]) == pytest.approx(0.75)
    assert directional_accuracy([-1.0, 0.0, 1.0], [-2.0, 0.0, 2.0]) == 1.0


def test_chronological_evaluation_does_not_fit_on_test_data() -> None:
    timestamps = pd.date_range("2024-01-01", periods=6, freq="h", tz="UTC")
    y = np.arange(6.0)
    result = chronological_evaluate(
        LastValueBaseline(),
        None,
        y,
        timestamps,
        train_fraction=0.5,
    )
    assert result["train_size"] == 3
    assert result["test_size"] == 3
    assert result["test_start"] == timestamps[3].isoformat()


def test_chronological_evaluation_rejects_unsorted_timestamps() -> None:
    timestamps = pd.date_range("2024-01-01", periods=4, freq="h", tz="UTC")
    with pytest.raises(ValueError, match="sorted"):
        chronological_evaluate(
            LastValueBaseline(), None, [1.0, 2.0, 3.0, 4.0], timestamps[::-1]
        )
