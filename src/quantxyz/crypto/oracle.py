"""Oracle-observation checks for DeFi research data."""

from __future__ import annotations


def stale_observation(age_seconds: float, max_age_seconds: float) -> bool:
    """Return whether an oracle observation exceeds the allowed freshness."""
    if age_seconds < 0.0 or max_age_seconds <= 0.0:
        raise ValueError("ages must be non-negative and the limit positive")
    return age_seconds > max_age_seconds
