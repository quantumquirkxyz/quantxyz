import numpy as np
import pytest

from quantxyz.numerics import (
    monte_carlo_expectation,
    monte_carlo_pi,
    solve_long_only_quadratic_program,
)


def test_monte_carlo_expectation_is_reproducible() -> None:
    sampler = lambda rng, size: rng.normal(size=size)
    function = lambda values: values**2
    first = monte_carlo_expectation(sampler, function, samples=2_000, seed=42)
    second = monte_carlo_expectation(sampler, function, samples=2_000, seed=42)
    assert first == second
    assert first["estimate"] == pytest.approx(1.0, abs=0.1)


def test_monte_carlo_pi_is_reasonable() -> None:
    assert monte_carlo_pi(samples=10_000, seed=42)["estimate"] == pytest.approx(np.pi, abs=0.05)


def test_quadratic_program_returns_simplex_weights() -> None:
    weights = solve_long_only_quadratic_program(
        np.diag([0.1, 0.2]), np.array([0.05, 0.10]), risk_aversion=1.0
    )
    assert np.all(weights >= 0)
    assert weights.sum() == pytest.approx(1.0)
