import numpy as np
import pytest

from quantxyz.stochastic import simulate_gbm_euler, simulate_gbm_milstein


@pytest.mark.parametrize("simulator", [simulate_gbm_euler, simulate_gbm_milstein])
def test_discretizations_are_reproducible_and_positive(simulator) -> None:
    first = simulator(100.0, 0.05, 0.2, 1.0, steps=100, paths=200, seed=7)
    second = simulator(100.0, 0.05, 0.2, 1.0, steps=100, paths=200, seed=7)
    assert first.shape == (200, 101)
    assert np.array_equal(first, second)
    assert np.all(first > 0)


def test_milstein_terminal_mean_matches_gbm_moment() -> None:
    paths = simulate_gbm_milstein(100.0, 0.05, 0.2, 1.0, steps=400, paths=20_000, seed=42)
    assert paths[:, -1].mean() == pytest.approx(100.0 * np.exp(0.05), rel=0.02)
