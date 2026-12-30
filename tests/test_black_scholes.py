import pytest

from quantxyz.greeks import black_scholes_greeks
from quantxyz.pricing import (
    black_scholes_delta,
    black_scholes_price,
    implied_volatility_newton,
)


def test_call_put_parity_without_dividend() -> None:
    call = black_scholes_price(100, 100, 1, 0.05, 0.2, "call")
    put = black_scholes_price(100, 100, 1, 0.05, 0.2, "put")
    assert call - put == pytest.approx(100 - 100 * 2.718281828459045**-0.05, rel=1e-10)


def test_call_is_monotone_in_spot() -> None:
    lower = black_scholes_price(95, 100, 1, 0.03, 0.25)
    higher = black_scholes_price(105, 100, 1, 0.03, 0.25)
    assert higher > lower


def test_put_delta_is_negative() -> None:
    assert black_scholes_delta(100, 100, 1, 0.05, 0.2, "put") < 0


def test_invalid_option_is_rejected() -> None:
    with pytest.raises(ValueError, match="option"):
        black_scholes_price(100, 100, 1, 0.05, 0.2, "binary")


def test_newton_implied_volatility_recovers_call_and_put() -> None:
    for option in ("call", "put"):
        market_price = black_scholes_price(100, 100, 1, 0.05, 0.2, option)
        recovered = implied_volatility_newton(market_price, 100, 100, 1, 0.05, option)
        assert recovered == pytest.approx(0.2, abs=1e-10)


def test_calendar_theta_has_the_correct_negative_sign() -> None:
    greeks = black_scholes_greeks(100, 100, 1, 0.05, 0.2, "call")
    assert greeks.theta == pytest.approx(-6.4140275464, abs=1e-9)
