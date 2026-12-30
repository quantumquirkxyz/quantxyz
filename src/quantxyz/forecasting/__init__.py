"""Leakage-aware forecasting primitives and deterministic baselines."""

from .baselines import LastValueBaseline, LinearRegressionBaseline
from .metrics import (
    chronological_evaluate,
    directional_accuracy,
    evaluate_predictions,
    mean_absolute_error,
    mean_squared_error,
)
from .targets import forward_return_target
from .validation import (
    TimeSeriesSplit,
    assert_no_future_features,
    chronological_split,
    chronological_splits,
    purged_splits,
)

__all__ = [
    "LastValueBaseline",
    "LinearRegressionBaseline",
    "TimeSeriesSplit",
    "assert_no_future_features",
    "chronological_evaluate",
    "chronological_split",
    "chronological_splits",
    "directional_accuracy",
    "evaluate_predictions",
    "forward_return_target",
    "mean_absolute_error",
    "mean_squared_error",
    "purged_splits",
]
