"""Leakage-aware time-series validation primitives."""

from .validation import (
    TimeSeriesSplit,
    assert_no_future_features,
    chronological_split,
    chronological_splits,
    purged_splits,
)

__all__ = [
    "TimeSeriesSplit",
    "assert_no_future_features",
    "chronological_split",
    "chronological_splits",
    "purged_splits",
]
