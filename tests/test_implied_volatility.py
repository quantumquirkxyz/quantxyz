import pytest

from quantxyz.pricing.black_scholes import black_scholes_price
from quantxyz.pricing.volatility import implied_volatility


def test_implied_volatility_recovers_input() -> None:
    price = black_scholes_price(100, 100, 1, 0.03, 0.2)
    assert implied_volatility(price, 100, 100, 1, 0.03) == pytest.approx(0.2, abs=1e-8)


def test_implied_volatility_rejects_out_of_bracket_price() -> None:
    with pytest.raises(ValueError, match="bracket"):
        implied_volatility(200, 100, 100, 1, 0.03)
