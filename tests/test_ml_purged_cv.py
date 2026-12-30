"""Tests for event-aware leakage controls in the ML curriculum."""

import numpy as np
import pytest

from quantxyz.ml.purged_cv import purged_train_indices, uniqueness_weights


def test_purges_every_event_overlapping_the_test_window() -> None:
    starts = [0, 2, 4, 5, 8, 10]
    ends = [2, 6, 5, 9, 11, 13]

    # Test row 2 is [4, 5); row 1 overlaps it, row 3 is in the one-unit
    # embargo, and rows 4 and 5 are outside both exclusion windows.
    assert purged_train_indices(starts, ends, [2], embargo=1) == [0, 4, 5]


def test_purges_an_event_that_starts_before_but_ends_inside_test() -> None:
    starts = [0, 3, 5, 8]
    ends = [10, 4, 7, 9]
    assert purged_train_indices(starts, ends, [2]) == [1, 3]


def test_datetime_embargo_is_applied_in_time_units() -> None:
    starts = np.array(["2024-01-01", "2024-01-03", "2024-01-06"], dtype="datetime64[D]")
    ends = np.array(["2024-01-02", "2024-01-05", "2024-01-07"], dtype="datetime64[D]")
    assert purged_train_indices(starts, ends, [1], np.timedelta64(1, "D")) == [0, 2]


def test_uniqueness_is_inverse_concurrency_integrated_over_each_event() -> None:
    starts = [0, 1, 3]
    ends = [3, 4, 5]
    weights = uniqueness_weights(starts, ends)

    # u0 = (1*1 + 2*(1/2))/3 = 2/3; event 2 has 1/2 concurrency
    # on [3,4) and is isolated on [4,5), hence (1/2 + 1)/2 = 3/4.
    np.testing.assert_allclose(weights, [2 / 3, 0.5, 0.75])
    assert np.all((weights > 0) & (weights <= 1))


@pytest.mark.parametrize(
    "starts,ends,test,embargo",
    [([0, 1], [0, 2], [1], 0), ([0, 1], [2, 3], [], 0), ([0, 1], [2, 3], [2], 0)],
)
def test_rejects_invalid_event_inputs(starts, ends, test, embargo) -> None:
    with pytest.raises(ValueError):
        purged_train_indices(starts, ends, test, embargo)
