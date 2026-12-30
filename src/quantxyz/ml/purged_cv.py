"""Leakage-aware contiguous validation split helpers."""

from __future__ import annotations


def purged_train_indices(
    n_observations: int, test_start: int, test_end: int, embargo: int = 0
) -> list[int]:
    """Return train indices excluding test observations and a post-test embargo.

    The interval is half-open: ``[test_start, test_end)``.  This deterministic
    primitive is deliberately agnostic about label horizons; callers can purge
    additional overlapping labels before invoking it.
    """
    if n_observations <= 0 or not 0 <= test_start < test_end <= n_observations:
        raise ValueError("invalid observation or test interval")
    if embargo < 0:
        raise ValueError("embargo must be non-negative")
    embargo_end = min(n_observations, test_end + embargo)
    return [index for index in range(n_observations) if not test_start <= index < embargo_end]


def walk_forward_splits(
    n_observations: int, train_size: int, test_size: int
) -> list[tuple[list[int], list[int]]]:
    """Create expanding-window walk-forward splits with no look-ahead."""
    if min(n_observations, train_size, test_size) <= 0:
        raise ValueError("sizes must be positive")
    splits: list[tuple[list[int], list[int]]] = []
    test_start = train_size
    while test_start + test_size <= n_observations:
        splits.append((list(range(test_start)), list(range(test_start, test_start + test_size))))
        test_start += test_size
    if not splits:
        raise ValueError("not enough observations for one split")
    return splits
