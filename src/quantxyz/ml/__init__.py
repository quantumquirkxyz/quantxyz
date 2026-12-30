"""Machine-learning primitives used by the alpha-research curriculum."""

from .labeling import triple_barrier_label
from .purged_cv import purged_train_indices, uniqueness_weights, walk_forward_splits
from .regularization import brier_score, ridge_scalar

__all__ = [
    "brier_score",
    "purged_train_indices",
    "ridge_scalar",
    "triple_barrier_label",
    "uniqueness_weights",
    "walk_forward_splits",
]
