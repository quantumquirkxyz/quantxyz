import numpy as np
import pytest

from quantxyz.calibration import calibration_diagnostics
from quantxyz.pde import finite_difference_black_scholes_price
from quantxyz.pricing import black_scholes_price
from quantxyz.variance_reduction import antithetic_expectation, control_variate_expectation


def test_finite_difference_call_matches_black_scholes_reference() -> None:
    reference = black_scholes_price(100.0, 100.0, 1.0, 0.05, 0.2)
    finite_difference = finite_difference_black_scholes_price(
        100.0, 100.0, 1.0, 0.05, 0.2, space_steps=240, time_steps=240
    )
    assert finite_difference == pytest.approx(reference, abs=0.08)


def test_finite_difference_put_call_inputs_and_expiry() -> None:
    put = finite_difference_black_scholes_price(
        100.0, 110.0, 0.0, 0.05, 0.2, option="put"
    )
    assert put == pytest.approx(10.0)
    with pytest.raises(ValueError, match="option"):
        finite_difference_black_scholes_price(100.0, 100.0, 1.0, 0.05, 0.2, option="digital")


def test_antithetic_estimator_is_reproducible() -> None:
    payoff = lambda draws: np.exp(0.2 * draws)
    first = antithetic_expectation(payoff, samples=2_000, seed=7)
    second = antithetic_expectation(payoff, samples=2_000, seed=7)
    assert first == second
    assert first["estimate"] == pytest.approx(np.exp(0.2**2 / 2), abs=0.03)


def test_control_variate_adjusts_to_known_mean() -> None:
    rng = np.random.default_rng(4)
    control = rng.normal(size=1_000)
    target = 2.0 * control + rng.normal(scale=0.2, size=1_000)
    result = control_variate_expectation(target, control, known_control_mean=0.0)
    assert result.coefficient == pytest.approx(2.0, abs=0.03)
    assert result.estimate == pytest.approx(0.0, abs=0.03)


def test_calibration_diagnostics_are_complete_and_deterministic() -> None:
    diagnostics = calibration_diagnostics(np.array([1.0, 2.0, 4.0]), np.array([1.1, 1.8, 4.0]))
    assert diagnostics["count"] == 3.0
    assert diagnostics["mean_error"] == pytest.approx(-0.0333333333)
    assert diagnostics["mae"] == pytest.approx(0.1)
    assert diagnostics["rmse"] == pytest.approx(np.sqrt(0.05 / 3.0))
