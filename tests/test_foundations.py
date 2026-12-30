import numpy as np
import pytest

from quantxyz.numerics import cholesky_factor, condition_number, qr_factor
from quantxyz.statistics import bootstrap_mean_interval, empirical_cdf, sample_mean


def test_cholesky_reconstructs_positive_definite_matrix() -> None:
    matrix = np.array([[4.0, 2.0], [2.0, 3.0]])
    factor = cholesky_factor(matrix)
    assert np.allclose(factor @ factor.T, matrix)


def test_qr_reconstructs_matrix() -> None:
    matrix = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])
    q, r = qr_factor(matrix)
    assert np.allclose(q @ r, matrix)
    assert np.allclose(q.T @ q, np.eye(2))


def test_condition_number_detects_ill_conditioning() -> None:
    assert condition_number(np.diag([1.0, 1e-8])) == pytest.approx(1e8)


def test_estimators_and_empirical_cdf() -> None:
    data = np.array([1.0, 2.0, 3.0])
    assert sample_mean(data) == pytest.approx(2.0)
    assert np.allclose(empirical_cdf(data, np.array([1.0, 2.5, 4.0])), [1 / 3, 2 / 3, 1.0])


def test_bootstrap_is_reproducible() -> None:
    data = np.arange(20.0)
    first = bootstrap_mean_interval(data, repetitions=500, seed=7)
    second = bootstrap_mean_interval(data, repetitions=500, seed=7)
    assert first == second


@pytest.mark.parametrize("bad", [np.array([]), np.array([[1.0]])])
def test_invalid_sample_is_rejected(bad: np.ndarray) -> None:
    with pytest.raises(ValueError):
        sample_mean(bad)
