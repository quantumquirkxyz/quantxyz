"""Probabilistic calibration summaries."""

from __future__ import annotations

from collections.abc import Sequence


def expected_calibration_error(
    probabilities: Sequence[float], outcomes: Sequence[int], bins: int = 10
) -> float:
    """Return equal-width expected calibration error.

    Each bin contributes ``n_b/n * |mean(p_b)-mean(y_b)|``.  Values at one
    are assigned to the last bin, avoiding an out-of-range edge case.
    """
    if len(probabilities) != len(outcomes) or not probabilities:
        raise ValueError("probabilities and outcomes must have equal non-zero length")
    if (
        bins <= 0
        or any(not 0 <= float(p) <= 1 for p in probabilities)
        or any(y not in (0, 1) for y in outcomes)
    ):
        raise ValueError("probabilities must lie in [0, 1] and outcomes must be binary")
    total = 0.0
    for bin_index in range(bins):
        members = [
            index
            for index, probability in enumerate(probabilities)
            if min(bins - 1, int(float(probability) * bins)) == bin_index
        ]
        if members:
            mean_probability = sum(float(probabilities[index]) for index in members) / len(members)
            mean_outcome = sum(outcomes[index] for index in members) / len(members)
            total += len(members) / len(probabilities) * abs(mean_probability - mean_outcome)
    return float(total)
