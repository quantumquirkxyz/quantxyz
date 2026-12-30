import numpy as np
import pytest

from quantxyz.numerics import explicit_heat_step, solve_tridiagonal


def test_thomas_algorithm_solves_two_by_two_system() -> None:
    result = solve_tridiagonal(
        np.array([-1.0]), np.array([2.0, 2.0]), np.array([-1.0]), np.array([1.0, 1.0])
    )
    assert np.allclose(result, np.array([1.0, 1.0]))


def test_explicit_heat_step_preserves_linear_profile() -> None:
    values = np.array([0.0, 1.0, 2.0, 3.0, 4.0])
    result = explicit_heat_step(values, alpha=1.0, dt=0.002, dx=0.1)
    assert np.allclose(result, values)


def test_explicit_heat_step_rejects_unstable_ratio() -> None:
    with pytest.raises(ValueError, match="ratio"):
        explicit_heat_step(np.array([0.0, 1.0, 0.0]), alpha=1.0, dt=0.01, dx=0.1)
