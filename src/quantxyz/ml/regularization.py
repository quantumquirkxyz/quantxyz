"""Closed-form educational regularizers."""

from __future__ import annotations


def ridge_scalar(feature: float, target: float, penalty: float) -> float:
    """Solve min_b (target - feature*b)^2 + penalty*b^2."""
    if penalty < 0:
        raise ValueError("penalty must be non-negative")
    denominator = feature * feature + penalty
    if denominator == 0:
        raise ValueError("feature and penalty cannot both be zero")
    return float(feature * target / denominator)


def brier_score(probabilities, outcomes) -> float:
    """Return mean squared probabilistic forecast error."""
    pairs = list(zip(probabilities, outcomes))
    if not pairs:
        raise ValueError("at least one forecast is required")
    return float(
        sum((float(probability) - float(outcome)) ** 2 for probability, outcome in pairs)
        / len(pairs)
    )
