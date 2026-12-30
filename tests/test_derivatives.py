import pytest

from quantxyz.curves import FlatDiscountCurve
from quantxyz.greeks import finite_difference_greeks
from quantxyz.instruments import EuropeanOption
from quantxyz.pricing import black_scholes_delta, black_scholes_price
from quantxyz.volatility_surfaces import GridVolatilitySurface, diagnose_static_arbitrage


def test_european_option_payoff_and_flat_curve() -> None:
    option = EuropeanOption(100.0, 1.0, "call", contract_multiplier=10.0)
    assert option.payoff(105.0) == 50.0
    assert FlatDiscountCurve(0.05).discount_factor(1.0) == pytest.approx(0.9512294245)


def test_finite_difference_delta_matches_black_scholes() -> None:
    def price(spot: float, vol: float, maturity: float, rate: float, _: float) -> float:
        return black_scholes_price(spot, 100.0, maturity, rate, vol, "call")

    numerical = finite_difference_greeks(price, spot=100.0, volatility=0.2, maturity=1.0, rate=0.05)
    analytic = black_scholes_delta(100.0, 100.0, 1.0, 0.05, 0.2, "call")
    assert numerical.delta == pytest.approx(analytic, rel=1e-5)
    assert numerical.gamma > 0


def test_surface_diagnostics_accept_regular_grid() -> None:
    surface = GridVolatilitySurface(
        (0.5, 1.0), (90.0, 100.0, 110.0), ((0.22, 0.20, 0.22), (0.24, 0.22, 0.24))
    )
    diagnostics = diagnose_static_arbitrage(
        surface,
        spot=100.0,
        rate=0.03,
        dividend_yield=0.0,
        maturities=(0.5, 1.0),
        strikes=(90.0, 100.0, 110.0),
    )
    assert all(item.passed for item in diagnostics)
