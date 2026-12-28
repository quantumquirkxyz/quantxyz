"""Leakage-aware validation helpers for ordered observations."""

from __future__ import annotations

import numpy as np


def chronological_split(
    timestamps: np.ndarray,
    train_fraction: float = 0.6,
    validation_fraction: float = 0.2,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return train, validation, and test indices without shuffling."""
    values = np.asarray(timestamps)
    if values.ndim != 1 or values.size < 3:
        raise ValueError("timestamps must be a one-dimensional array with at least 3 values")
    if not np.all(values[:-1] <= values[1:]):
        raise ValueError("timestamps must be sorted in non-decreasing order")
    if not 0.0 < train_fraction < 1.0:
        raise ValueError("train_fraction must be between zero and one")
    if not 0.0 < validation_fraction < 1.0:
        raise ValueError("validation_fraction must be between zero and one")
    if train_fraction + validation_fraction >= 1.0:
        raise ValueError("train and validation fractions must leave a test set")

    train_end = max(1, int(values.size * train_fraction))
    validation_end = max(train_end + 1, int(values.size * (train_fraction + validation_fraction)))
    validation_end = min(validation_end, values.size - 1)
    return (
        np.arange(train_end),
        np.arange(train_end, validation_end),
        np.arange(validation_end, values.size),
    )


def assert_no_future_features(feature_times: np.ndarray, label_times: np.ndarray) -> None:
    """Reject observations whose features are timestamped after their labels."""
    features = np.asarray(feature_times)
    labels = np.asarray(label_times)
    if features.shape != labels.shape:
        raise ValueError("feature_times and label_times must have identical shapes")
    if not np.all(features <= labels):
        raise ValueError("future feature detected")
