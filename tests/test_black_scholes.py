import pytest

from quantxyz.pricing import black_scholes_delta, black_scholes_price


def test_call_put_parity_without_dividend() -> None:
    call = black_scholes_price(100, 100, 1, 0.05, 0.2, "call")
    put = black_scholes_price(100, 100, 1, 0.05, 0.2, "put")
    assert call - put == pytest.approx(100 - 100 * 2.718281828459045 ** -0.05, rel=1e-10)


def test_call_is_monotone_in_spot() -> None:
    lower = black_scholes_price(95, 100, 1, 0.03, 0.25)
    higher = black_scholes_price(105, 100, 1, 0.03, 0.25)
    assert higher > lower


def test_put_delta_is_negative() -> None:
    assert black_scholes_delta(100, 100, 1, 0.05, 0.2, "put") < 0


def test_invalid_option_is_rejected() -> None:
    with pytest.raises(ValueError, match="option"):
        black_scholes_price(100, 100, 1, 0.05, 0.2, "binary")
