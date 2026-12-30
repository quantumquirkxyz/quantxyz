"""Leakage-aware validation for labels with event start and end times.

An observation is an event ``[t0, t1)``: its features are available at ``t0``
and its label may use information until ``t1``. A training event is unsafe
when its interval overlaps any test event.
"""

from __future__ import annotations

from collections.abc import Sequence
from itertools import pairwise
from typing import Any, cast

import numpy as np


def _event_arrays(
    event_starts: Sequence[object], event_ends: Sequence[object]
) -> tuple[np.ndarray, np.ndarray]:
    """Validate and convert event boundaries to a comparable numeric scale."""
    starts = np.asarray(event_starts)
    ends = np.asarray(event_ends)
    if starts.ndim != 1 or ends.ndim != 1 or starts.size == 0 or starts.size != ends.size:
        raise ValueError("event_starts and event_ends must be equal, non-empty vectors")
    if np.issubdtype(starts.dtype, np.datetime64) or np.issubdtype(ends.dtype, np.datetime64):
        try:
            starts = starts.astype("datetime64[ns]").astype(np.int64)
            ends = ends.astype("datetime64[ns]").astype(np.int64)
        except (TypeError, ValueError, OverflowError) as exc:
            raise ValueError("datetime event boundaries must be valid") from exc
    else:
        try:
            starts = starts.astype(float)
            ends = ends.astype(float)
        except (TypeError, ValueError) as exc:
            raise ValueError("event boundaries must be numeric or datetime-like") from exc
    if not np.all(np.isfinite(starts)) or not np.all(np.isfinite(ends)):
        raise ValueError("event boundaries must be finite")
    if not np.all(ends > starts):
        raise ValueError("every event must satisfy t1 > t0")
    return starts, ends


def _numeric_embargo(embargo: object) -> float:
    """Convert an embargo to the numeric scale used by validated boundaries."""
    if isinstance(embargo, np.timedelta64):
        value = float(embargo.astype("timedelta64[ns]").astype(np.int64))
    else:
        try:
            value = float(cast(Any, embargo))
        except (TypeError, ValueError) as exc:
            raise ValueError("embargo must be a non-negative duration") from exc
    if not np.isfinite(value) or value < 0:
        raise ValueError("embargo must be a finite non-negative duration")
    return value


def purged_train_indices(
    event_starts: Sequence[object],
    event_ends: Sequence[object],
    test_indices: Sequence[int],
    embargo: object = 0,
) -> list[int]:
    """Return training rows safe relative to a test event set.

    Events use half-open intervals ``[t0, t1)``. All training events that
    overlap the test window are removed, including events that start before the
    fold and finish inside it. An additional embargo removes events whose
    ``t0`` lies in ``[max(test_t1), max(test_t1) + embargo)``.

    ``test_indices`` contains positional row numbers, not timestamps. For
    datetime events, use a ``numpy.timedelta64`` embargo.
    """
    starts, ends = _event_arrays(event_starts, event_ends)
    try:
        test = np.asarray(list(test_indices), dtype=int)
    except (TypeError, ValueError) as exc:
        raise ValueError("test_indices must contain integer row positions") from exc
    if test.ndim != 1 or test.size == 0 or np.any(test < 0) or np.any(test >= starts.size):
        raise ValueError("test_indices must be non-empty and within the event table")
    if np.unique(test).size != test.size:
        raise ValueError("test_indices must not contain duplicates")

    test_start = float(np.min(starts[test]))
    test_end = float(np.max(ends[test]))
    embargo_end = test_end + _numeric_embargo(embargo)
    overlaps_test = (starts < test_end) & (ends > test_start)
    in_embargo = (starts >= test_end) & (starts < embargo_end)
    excluded = overlaps_test | in_embargo
    excluded[test] = True
    return np.flatnonzero(~excluded).astype(int).tolist()


def uniqueness_weights(
    event_starts: Sequence[object], event_ends: Sequence[object]
) -> np.ndarray:
    """Return average inverse-concurrency weights for each event.

    If ``c(t)`` is the number of active events, the weight is

    ``u_i = (1 / (t1_i - t0_i)) * integral(1 / c(t), t0_i, t1_i)``.

    Concurrency is piecewise constant between event boundaries, so the
    integral is evaluated exactly by a boundary sweep.
    """
    starts, ends = _event_arrays(event_starts, event_ends)
    weights = np.zeros(starts.size, dtype=float)
    for index, (start, end) in enumerate(zip(starts, ends, strict=True)):
        active = (starts < end) & (ends > start)
        # Other events may begin before or end after event ``index``.  Their
        # boundaries affect concurrency only when they lie inside this event;
        # retaining an outside boundary would incorrectly integrate beyond
        # ``[start, end)`` and can produce weights greater than one.
        boundaries = np.unique(
            np.concatenate(
                (
                    [start, end],
                    starts[active & (starts > start) & (starts < end)],
                    ends[active & (ends > start) & (ends < end)],
                )
            )
        )
        duration = end - start
        for left, right in pairwise(boundaries):
            if right <= left:
                continue
            midpoint = (left + right) / 2.0
            concurrency = np.count_nonzero((starts <= midpoint) & (ends > midpoint))
            if concurrency:
                weights[index] += (right - left) / duration / concurrency
    return weights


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
