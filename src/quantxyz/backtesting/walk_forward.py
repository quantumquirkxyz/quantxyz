"""Leakage-aware walk-forward split scaffolding."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass


@dataclass(frozen=True)
class WalkForwardWindow:
    """Half-open train and test index ranges."""

    train_start: int
    train_end: int
    test_start: int
    test_end: int

    def __post_init__(self) -> None:
        if not (0 <= self.train_start < self.train_end <= self.test_start < self.test_end):
            raise ValueError("walk-forward indices must be ordered and non-empty")

    @property
    def train_indices(self) -> range:
        return range(self.train_start, self.train_end)

    @property
    def test_indices(self) -> range:
        return range(self.test_start, self.test_end)


def walk_forward_windows(
    n_observations: int,
    *,
    train_size: int,
    test_size: int,
    step: int | None = None,
    expanding: bool = True,
) -> Iterator[WalkForwardWindow]:
    """Yield chronological train/test windows without shuffling."""
    if min(n_observations, train_size, test_size) <= 0:
        raise ValueError("observation and window sizes must be positive")
    stride = test_size if step is None else step
    if stride <= 0:
        raise ValueError("step must be positive")
    start = 0
    while start + train_size + test_size <= n_observations:
        train_start = 0 if expanding else start
        train_end = start + train_size
        test_start = train_end
        test_end = test_start + test_size
        yield WalkForwardWindow(train_start, train_end, test_start, test_end)
        start += stride


def collect_walk_forward_scores(
    observations: Iterable[float],
    *,
    train_size: int,
    test_size: int,
    score: Callable[[tuple[float, ...], tuple[float, ...]], float],
    step: int | None = None,
    expanding: bool = True,
) -> tuple[float, ...]:
    """Evaluate a caller-supplied score on chronological windows.

    score(train, test) must fit using only train and return one scalar score.
    """
    values = tuple(float(value) for value in observations)
    scores: list[float] = []
    for window in walk_forward_windows(
        len(values),
        train_size=train_size,
        test_size=test_size,
        step=step,
        expanding=expanding,
    ):
        train = tuple(values[index] for index in window.train_indices)
        test = tuple(values[index] for index in window.test_indices)
        scores.append(float(score(train, test)))
    return tuple(scores)
