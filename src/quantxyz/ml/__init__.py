"""Machine-learning primitives used by the alpha-research curriculum."""

from .conformal import conformal_quantile, empirical_coverage, prediction_interval
from .evaluation_runner import ForecastEvaluation, evaluate_forecasting
from .labeling import triple_barrier_label
from .purged_cv import purged_train_indices, uniqueness_weights, walk_forward_splits
from .regularization import brier_score, ridge_scalar

__all__ = [
    "ForecastEvaluation",
    "brier_score",
    "conformal_quantile",
    "empirical_coverage",
    "evaluate_forecasting",
    "prediction_interval",
    "purged_train_indices",
    "ridge_scalar",
    "triple_barrier_label",
    "uniqueness_weights",
    "walk_forward_splits",
]
