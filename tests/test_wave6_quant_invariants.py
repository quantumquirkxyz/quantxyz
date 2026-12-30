"""Wave 6 invariant tests for the beginner-to-production quant path.

The cases below intentionally test identities and limiting behavior rather than
hard-coded implementation details.  Parametrization gives broad coverage while
keeping each assertion tied to a mathematical contract.
"""

from __future__ import annotations

from math import exp

import numpy as np
import pytest

from quantxyz.backtesting.costs import net_return, transaction_cost
from quantxyz.crypto.amm import constant_product_swap, marginal_price
from quantxyz.forecasting.metrics import (
    directional_accuracy,
    mean_absolute_error,
    mean_squared_error,
)
from quantxyz.greeks.analytic import black_scholes_greeks
from quantxyz.math.calculus import central_derivative, trapezoid


@pytest.mark.parametrize(
    ("reserve_in", "reserve_out", "amount_in", "fee"),
    [
        (100.0 + i * 17.0, 200.0 + i * 11.0, 0.1 + i * 0.7, i / 1000.0)
        for i in range(1, 36)
    ],
)
def test_amm_swap_preserves_or_increases_invariant(
    reserve_in: float, reserve_out: float, amount_in: float, fee: float
) -> None:
    result = constant_product_swap(reserve_in, reserve_out, amount_in, fee)
    before = reserve_in * reserve_out
    after = result.reserve_in_after * result.reserve_out_after
    assert result.amount_out > 0.0
    assert result.fee_paid == pytest.approx(amount_in * fee)
    assert after >= before


@pytest.mark.parametrize(
    ("reserve_in", "reserve_out"),
    [(10.0 + i, 25.0 + 2.5 * i) for i in range(1, 31)],
)
def test_amm_marginal_price_is_reserve_ratio(reserve_in: float, reserve_out: float) -> None:
    assert marginal_price(reserve_in, reserve_out) == pytest.approx(reserve_out / reserve_in)


@pytest.mark.parametrize(
    ("actual", "predicted"),
    [
        (
            np.array([i - 3.0, 2.0 * i + 1.0, -i - 0.5]),
            np.array([i - 2.0, 2.0 * i - 1.0, -i + 0.25]),
        )
        for i in range(1, 31)
    ],
)
def test_forecast_metrics_match_direct_definitions(
    actual: np.ndarray, predicted: np.ndarray
) -> None:
    errors = actual - predicted
    assert mean_squared_error(actual, predicted) == pytest.approx(float(np.mean(errors**2)))
    assert mean_absolute_error(actual, predicted) == pytest.approx(float(np.mean(np.abs(errors))))
    assert directional_accuracy(actual, predicted) == pytest.approx(
        float(np.mean(np.sign(actual) == np.sign(predicted)))
    )


@pytest.mark.parametrize(
    ("notional", "commission", "spread", "slippage"),
    [
        (np.array([10.0 + i, 20.0 + 2.0 * i]), i, i / 2.0, i / 4.0)
        for i in range(1, 31)
    ],
)
def test_transaction_cost_is_linear_in_notional_and_bps(
    notional: np.ndarray, commission: float, spread: float, slippage: float
) -> None:
    expected = notional * (commission + spread + slippage) / 10_000.0
    observed = transaction_cost(
        notional,
        commission_bps=commission,
        spread_bps=spread,
        slippage_bps=slippage,
    )
    assert np.allclose(observed, expected)
    assert np.all(observed >= 0.0)


@pytest.mark.parametrize(
    ("gross", "turnover", "cost_rate"),
    [(i / 1000.0, 0.5 + i / 20.0, 0.001 + i / 100_000.0) for i in range(1, 26)],
)
def test_scalar_net_return_subtracts_explicit_cost(
    gross: float, turnover: float, cost_rate: float
) -> None:
    assert net_return(gross, turnover, cost_rate) == pytest.approx(gross - turnover * cost_rate)


@pytest.mark.parametrize("x", [i / 7.0 for i in range(-12, 13)])
def test_central_derivative_recovers_quadratic_derivative(x: float) -> None:
    assert central_derivative(lambda value: value**2 + 3.0 * value - 1.0, x) == pytest.approx(
        2.0 * x + 3.0, abs=1e-8
    )


@pytest.mark.parametrize("right", [0.5 + i / 10.0 for i in range(1, 21)])
def test_trapezoid_integrates_linear_function(right: float) -> None:
    expected = 0.5 * right**2 + 2.0 * right
    assert trapezoid(lambda value: value + 2.0, 0.0, right, intervals=200) == pytest.approx(
        expected, abs=1e-8
    )


@pytest.mark.parametrize(
    ("spot", "strike", "maturity", "rate", "volatility", "dividend"),
    [
        (80.0 + i, 90.0 + 0.5 * i, 0.1 + i / 20.0, 0.01 + i / 1000.0, 0.12 + i / 200.0, i / 5000.0)
        for i in range(1, 26)
    ],
)
def test_black_scholes_delta_parity(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    dividend: float,
) -> None:
    call = black_scholes_greeks(spot, strike, maturity, rate, volatility, "call", dividend)
    put = black_scholes_greeks(spot, strike, maturity, rate, volatility, "put", dividend)
    assert call.delta - put.delta == pytest.approx(exp(-dividend * maturity))
    assert call.gamma == pytest.approx(put.gamma)
    assert call.vega == pytest.approx(put.vega)
