import pytest

from quantxyz.pricing.black_scholes import black_scholes_price
from quantxyz.pricing.bsm_chain import (
    bsm_pde_residual,
    discounted_forward_expectation,
    log_gbm_drift,
    risk_neutral_log_drift,
)


def test_ito_log_drift_and_risk_neutral_drift() -> None:
    assert log_gbm_drift(0.08, 0.2) == pytest.approx(0.06)
    assert risk_neutral_log_drift(0.05, 0.01, 0.2) == pytest.approx(0.02)


def test_discounted_expectation_matches_analytic_reference() -> None:
    args = (100.0, 105.0, 1.0, 0.03, 0.2)
    assert discounted_forward_expectation(*args) == pytest.approx(
        black_scholes_price(*args), abs=1.0e-12
    )


def test_bsm_pde_residual_is_zero_for_a_local_solution_point() -> None:
    residual = bsm_pde_residual(10.0, -6.0, 0.5, 0.02, 100.0, 0.05, 0.2)
    assert residual == pytest.approx(0.0)
