import pytest

from quantxyz.pricing.black_scholes import black_scholes_price
from quantxyz.pricing.hedging import hedge_pnl_attribution, one_step_delta_hedge_pnl
from quantxyz.pricing.risk_neutral import put_call_parity_residual, risk_neutral_monte_carlo_price


def test_risk_neutral_monte_carlo_converges_to_bsm() -> None:
    reference = black_scholes_price(100.0, 105.0, 1.0, 0.03, 0.2)
    estimate, standard_error = risk_neutral_monte_carlo_price(
        100.0, 105.0, 1.0, 0.03, 0.2, paths=50_000, seed=11
    )
    assert abs(estimate - reference) < 4.0 * standard_error


def test_put_call_parity_and_hedge_attribution_are_consistent() -> None:
    args = (100.0, 105.0, 1.0, 0.03, 0.2)
    call = black_scholes_price(*args, option="call", dividend_yield=0.01)
    put = black_scholes_price(*args, option="put", dividend_yield=0.01)
    assert put_call_parity_residual(call, put, *args[:3], args[3], 0.01) == pytest.approx(0.0)
    attribution = hedge_pnl_attribution(100.0, 102.0, 105.0, 1.0, 1 / 252, 0.03, 0.2)
    assert attribution["total"] == pytest.approx(
        attribution["delta"] + attribution["gamma"] + attribution["theta"] + attribution["residual"]
    )
    assert one_step_delta_hedge_pnl(100.0, 102.0, 105.0, 1.0, 1 / 252, 0.03, 0.2) == pytest.approx(
        one_step_delta_hedge_pnl(100.0, 102.0, 105.0, 1.0, 1 / 252, 0.03, 0.2, dividend_yield=0.0)
    )
