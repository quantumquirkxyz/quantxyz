"""Validation schemes for ordered observations."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class TimeSeriesSplit:
    """One chronological train/test split represented by integer positions."""

    train: np.ndarray
    test: np.ndarray


def _validate_split_args(n_samples: int, n_splits: int, test_size: int) -> None:
    if n_samples <= 0 or n_splits <= 0 or test_size <= 0:
        raise ValueError("n_samples, n_splits, and test_size must be positive")
    if n_splits * test_size >= n_samples:
        raise ValueError("splits and test_size leave no observations for training")


def chronological_splits(
    n_samples: int,
    *,
    n_splits: int,
    test_size: int,
    expanding: bool = True,
) -> tuple[TimeSeriesSplit, ...]:
    """Create forward-only splits with no future observations in training data."""
    _validate_split_args(n_samples, n_splits, test_size)
    first_test_start = n_samples - n_splits * test_size
    splits: list[TimeSeriesSplit] = []
    for split_number in range(n_splits):
        test_start = first_test_start + split_number * test_size
        train_start = 0 if expanding else split_number * test_size
        splits.append(
            TimeSeriesSplit(
                train=np.arange(train_start, test_start, dtype=int),
                test=np.arange(test_start, test_start + test_size, dtype=int),
            )
        )
    return tuple(splits)


def purged_splits(
    n_samples: int,
    *,
    n_splits: int,
    test_size: int,
    purge: int = 0,
    embargo: int = 0,
) -> tuple[TimeSeriesSplit, ...]:
    """Create forward splits excluding observations adjacent to each test interval.

    ``purge`` removes observations immediately before the test interval.
    ``embargo`` is recorded as a required non-negative gap after the interval;
    forward-only splits never use future observations as training data, so the
    embargo does not change their index arrays.
    """
    _validate_split_args(n_samples, n_splits, test_size)
    if purge < 0 or embargo < 0:
        raise ValueError("purge and embargo must be non-negative")
    splits: list[TimeSeriesSplit] = []
    for base in chronological_splits(n_samples, n_splits=n_splits, test_size=test_size):
        test_start = int(base.test[0])
        train_end = max(0, test_start - purge)
        splits.append(TimeSeriesSplit(train=np.arange(train_end, dtype=int), test=base.test))
    return tuple(splits)


def chronological_split(
    timestamps: np.ndarray,
    train_fraction: float = 0.6,
    validation_fraction: float = 0.2,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return train, validation, and test indices without shuffling."""
    values = np.asarray(timestamps)
    if values.ndim != 1 or values.size < 3:
        raise ValueError("timestamps must be one-dimensional with at least 3 values")
    if not np.all(values[:-1] <= values[1:]):
        raise ValueError("timestamps must be sorted")
    if not 0.0 < train_fraction < 1.0 or not 0.0 < validation_fraction < 1.0:
        raise ValueError("fractions must lie between zero and one")
    if train_fraction + validation_fraction >= 1.0:
        raise ValueError("fractions must leave a test set")
    train_end = max(1, int(values.size * train_fraction))
    validation_end = min(
        max(train_end + 1, int(values.size * (train_fraction + validation_fraction))),
        values.size - 1,
    )
    return (
        np.arange(train_end),
        np.arange(train_end, validation_end),
        np.arange(validation_end, values.size),
    )


def assert_no_future_features(feature_times: np.ndarray, label_times: np.ndarray) -> None:
    """Reject features timestamped after their corresponding labels."""
    features = np.asarray(feature_times)
    labels = np.asarray(label_times)
    if features.shape != labels.shape:
        raise ValueError("feature_times and label_times must have identical shapes")
    if not np.all(features <= labels):
        raise ValueError("future feature detected")
