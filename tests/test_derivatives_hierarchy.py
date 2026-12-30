import math

import numpy as np
import pytest

from quantxyz.calibration import SVIParameters, calibrate_raw_svi
from quantxyz.greeks import black_scholes_vanna_volga
from quantxyz.pricing import black_scholes_price, crr_european_price


def test_crr_converges_to_black_scholes() -> None:
    closed_form = black_scholes_price(100.0, 100.0, 1.0, 0.05, 0.2)
    tree = crr_european_price(100.0, 100.0, 1.0, 0.05, 0.2, 2000)
    assert tree == pytest.approx(closed_form, abs=2e-3)


def test_crr_put_call_parity() -> None:
    call = crr_european_price(100.0, 95.0, 0.75, 0.03, 0.25, 100)
    put = crr_european_price(100.0, 95.0, 0.75, 0.03, 0.25, 100, "put")
    assert call - put == pytest.approx(100.0 - 95.0 * math.exp(-0.03 * 0.75), abs=1e-10)


def test_higher_order_greeks_match_central_differences() -> None:
    spot, strike, maturity, rate, volatility = 100.0, 105.0, 1.2, 0.03, 0.24
    vanna, volga = black_scholes_vanna_volga(spot, strike, maturity, rate, volatility)
    h = 1e-5

    def delta(vol: float, underlying: float) -> float:
        return (
            black_scholes_price(underlying + h, strike, maturity, rate, vol)
            - black_scholes_price(underlying - h, strike, maturity, rate, vol)
        ) / (2 * h)

    numerical_vanna = (delta(volatility + h, spot) - delta(volatility - h, spot)) / (2 * h)
    vega_up = (
        black_scholes_price(spot, strike, maturity, rate, volatility + h)
        - black_scholes_price(spot, strike, maturity, rate, volatility)
    ) / h
    vega_down = (
        black_scholes_price(spot, strike, maturity, rate, volatility)
        - black_scholes_price(spot, strike, maturity, rate, volatility - h)
    ) / h
    numerical_volga = (vega_up - vega_down) / h
    assert vanna == pytest.approx(numerical_vanna, rel=1e-4)
    assert volga == pytest.approx(numerical_volga, rel=1e-4)


def test_raw_svi_recovers_synthetic_slice() -> None:
    true = SVIParameters(0.02, 0.18, -0.25, 0.01, 0.30)
    k = np.linspace(-0.5, 0.5, 21)
    fitted = calibrate_raw_svi(
        k, np.asarray(true.total_variance(k)), SVIParameters(0.03, 0.2, 0, 0, 0.2)
    )
    assert (
        np.max(np.abs(np.asarray(fitted.total_variance(k)) - np.asarray(true.total_variance(k))))
        < 1e-8
    )
