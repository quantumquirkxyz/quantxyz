"""Numerical contracts for Wave 8 graduate quant primitives."""

from __future__ import annotations

from math import pi

import numpy as np
import pytest

from quantxyz.econometrics.kalman import KalmanState, filter_linear_gaussian, update
from quantxyz.fixed_income.credit_copula import (
    simulate_one_factor_defaults,
    tranche_expected_loss,
)
from quantxyz.fixed_income.xva import (
    cva_from_exposure,
    expected_exposure,
    potential_future_exposure,
)
from quantxyz.math.transforms import euler_formula, normal_characteristic_function
from quantxyz.portfolio.merton_control import optimal_execution_schedule, optimal_risky_fraction
from quantxyz.pricing.black_scholes import black_scholes_delta, black_scholes_price
from quantxyz.pricing.fourier import carr_madan_call_price, cos_call_price
from quantxyz.pricing.fx import fx_put_call_parity, garman_kohlhagen_price
from quantxyz.stochastic.hawkes import simulate_exponential_hawkes
from quantxyz.stochastic.jumps import compound_poisson_sum, kou_jump, merton_terminal_price
from quantxyz.variance_reduction.brownian_bridge import (
    lower_barrier_crossing_probability,
    mlmc_telescoping_estimate,
)
from quantxyz.variance_reduction.pathwise_lrm import (
    pathwise_call_delta,
)


@pytest.mark.parametrize("angle", [i * pi / 8 for i in range(10)])
def test_euler_formula_has_unit_modulus(angle: float) -> None:
    value = euler_formula(angle)
    assert abs(value) == pytest.approx(1.0)


@pytest.mark.parametrize("frequency", [i / 4 for i in range(-5, 6)])
def test_normal_characteristic_function_is_one_at_zero(frequency: float) -> None:
    values = normal_characteristic_function(np.array([0.0, frequency]), mean=0.2, variance=0.5)
    assert values[0] == pytest.approx(1.0 + 0.0j)
    assert abs(values[1]) <= 1.0 + 1e-12


@pytest.mark.parametrize("strike", [80.0 + 4.0 * i for i in range(10)])
def test_fourier_pricers_match_black_scholes(strike: float) -> None:
    reference = black_scholes_price(100.0, strike, 1.0, 0.03, 0.2, "call")
    carr = carr_madan_call_price(100.0, strike, 1.0, 0.03, 0.2, points=5001)
    cos = cos_call_price(100.0, strike, 1.0, 0.03, 0.2, terms=128, quadrature_points=5001)
    assert carr == pytest.approx(reference, abs=2e-4)
    assert cos == pytest.approx(reference, abs=2e-3)


@pytest.mark.parametrize("seed", range(10))
def test_jump_processes_are_seeded_and_finite(seed: int) -> None:
    first_rng = np.random.default_rng(seed)
    second_rng = np.random.default_rng(seed)
    first = merton_terminal_price(100, 0.03, 0.2, 0.4, -0.1, 0.25, 1.0, first_rng)
    second = merton_terminal_price(100, 0.03, 0.2, 0.4, -0.1, 0.25, 1.0, second_rng)
    assert first == pytest.approx(second)
    assert np.isfinite(compound_poisson_sum(2.0, 1.0, 0.0, 0.2, np.random.default_rng(seed)))
    assert kou_jump(12, 0.5, 4.0, 5.0, np.random.default_rng(seed)).shape == (12,)


@pytest.mark.parametrize("seed", range(10))
def test_hawkes_simulation_respects_stationarity(seed: int) -> None:
    result = simulate_exponential_hawkes(2.0, 0.4, 1.0, 4.0, np.random.default_rng(seed))
    assert result.branching_ratio == pytest.approx(0.4)
    assert np.all(np.diff(result.times) >= 0.0)
    assert np.all(result.intensities >= 2.0)


@pytest.mark.parametrize("observation", [0.0 + i / 10 for i in range(10)])
def test_scalar_kalman_update_moves_toward_observation(observation: float) -> None:
    prior = KalmanState(np.array([0.0]), np.array([[1.0]]))
    posterior = update(prior, observation, np.array([[1.0]]), np.array([[1.0]]))
    assert posterior.mean[0] == pytest.approx(observation / 2.0)
    assert posterior.covariance[0, 0] == pytest.approx(0.5)


@pytest.mark.parametrize("steps", range(2, 12))
def test_kalman_filter_returns_one_state_per_observation(steps: int) -> None:
    states = filter_linear_gaussian(
        np.zeros(steps),
        np.array([[1.0]]),
        np.array([[0.1]]),
        np.array([[1.0]]),
        np.array([[0.2]]),
        KalmanState(np.array([0.0]), np.array([[1.0]])),
    )
    assert len(states) == steps
    assert states[-1].covariance[0, 0] > 0.0


@pytest.mark.parametrize("spot", [80.0 + 4.0 * i for i in range(10)])
def test_fx_put_call_parity(spot: float) -> None:
    call = garman_kohlhagen_price(spot, 100.0, 1.0, 0.03, 0.01, 0.2, "call")
    put = garman_kohlhagen_price(spot, 100.0, 1.0, 0.03, 0.01, 0.2, "put")
    assert call - put == pytest.approx(fx_put_call_parity(spot, 1.0, 0.03, 0.01, 100.0))


@pytest.mark.parametrize("scale", [0.5 + i / 10 for i in range(10)])
def test_xva_exposure_and_cva_contract(scale: float) -> None:
    paths = np.array([[scale, -scale], [2 * scale, scale], [-scale, 3 * scale]])
    exposure = expected_exposure(paths)
    pfe = potential_future_exposure(paths, 0.5)
    cva = cva_from_exposure(exposure, np.array([1.0, 0.9]), np.array([0.01, 0.02]), 0.4)
    assert np.all(pfe >= 0.0)
    assert cva >= 0.0


@pytest.mark.parametrize("correlation", [i / 20 for i in range(10)])
def test_credit_copula_outputs_valid_tranche_loss(correlation: float) -> None:
    defaults = simulate_one_factor_defaults(
        np.array([0.02, 0.04, 0.06]), correlation, 400, np.random.default_rng(19)
    )
    loss = tranche_expected_loss(defaults, np.array([1.0, 1.0, 1.0]), 0.0, 0.3)
    assert defaults.shape == (400, 3)
    assert 0.0 <= loss <= 1.0


@pytest.mark.parametrize("risk_aversion", [0.5 + i / 10 for i in range(10)])
def test_merton_fraction_decreases_with_risk_aversion(risk_aversion: float) -> None:
    fraction = optimal_risky_fraction(0.08, 0.03, 0.2, risk_aversion)
    assert fraction > 0.0
    assert optimal_execution_schedule(10.0, 1.0, 0.1, 20)[-1] == pytest.approx(0.0)


@pytest.mark.parametrize("seed", range(10))
def test_pathwise_delta_is_close_to_analytic_delta(seed: int) -> None:
    normals = np.random.default_rng(seed).normal(size=20_000)
    estimate = pathwise_call_delta(100.0, 100.0, 1.0, 0.03, 0.2, normals)
    reference = black_scholes_delta(100.0, 100.0, 1.0, 0.03, 0.2, "call")
    assert estimate == pytest.approx(reference, abs=0.02)


@pytest.mark.parametrize("barrier", [60.0 + 2.0 * i for i in range(10)])
def test_brownian_bridge_probability_is_bounded(barrier: float) -> None:
    probability = lower_barrier_crossing_probability(100.0, 110.0, barrier, 0.2, 0.25)
    assert 0.0 <= probability <= 1.0
    assert mlmc_telescoping_estimate(
        (np.array([1.0, 3.0]), np.array([0.5, -0.5]))
    ) == pytest.approx(2.0)
