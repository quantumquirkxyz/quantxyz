"""Machine-learning primitives used by the alpha-research curriculum."""

from .labeling import triple_barrier_label
from .regularization import brier_score, ridge_scalar

__all__ = ["brier_score", "ridge_scalar", "triple_barrier_label"]
