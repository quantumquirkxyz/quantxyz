import numpy as np
import pytest

from quantxyz.numerics import (
    bisection,
    composite_simpson,
    composite_trapezoid,
    loglog_convergence_slope,
    monte_carlo_pi,
    newton,
    root_mean_square_error,
)


def test_bisection_and_newton_find_same_quadratic_root() -> None:
    function = lambda x: x * x - 2.0
    derivative = lambda x: 2.0 * x
    bisection_root, bisection_iterations = bisection(function, 0.0, 2.0)
    newton_root, newton_iterations = newton(function, derivative, 1.5)

    assert bisection_root == pytest.approx(np.sqrt(2.0), abs=1e-11)
    assert newton_root == pytest.approx(np.sqrt(2.0), abs=1e-11)
    assert bisection_iterations > newton_iterations


def test_root_finders_reject_invalid_or_unbracketed_inputs() -> None:
    with pytest.raises(ValueError, match="bracket"):
        bisection(lambda x: x * x + 1.0, -1.0, 1.0)
    with pytest.raises(ZeroDivisionError, match="zero"):
        newton(lambda _: 1.0, lambda _: 0.0, 0.0)


def test_simpson_is_more_accurate_than_trapezoid_for_a_quartic() -> None:
    function = lambda x: x**4
    exact = 0.2
    trapezoid_error = abs(composite_trapezoid(function, 0.0, 1.0, intervals=10) - exact)
    simpson_error = abs(composite_simpson(function, 0.0, 1.0, intervals=10) - exact)
    assert simpson_error < trapezoid_error
    assert simpson_error == pytest.approx(1.333333333333e-05, abs=1e-12)


def test_sde_diagnostics_recover_a_power_law() -> None:
    steps = np.array([0.5, 0.25, 0.125, 0.0625])
    errors = 3.0 * steps**1.5
    assert loglog_convergence_slope(steps, errors) == pytest.approx(1.5)
    assert root_mean_square_error(np.array([1.0, 3.0]), np.array([1.0, 2.0])) == pytest.approx(
        np.sqrt(0.5)
    )


def test_monte_carlo_pi_reports_scaled_standard_error() -> None:
    result = monte_carlo_pi(samples=10_000, seed=42)
    assert result["estimate"] == pytest.approx(np.pi, abs=0.05)
    assert result["standard_error"] > 0.0
