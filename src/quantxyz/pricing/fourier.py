"""Fourier and COS pricing references for European options.

The implementation uses the log-price characteristic function.  Carr--Madan
uses exponential damping; the COS routine reconstructs the density on a finite
cumulant interval. Both functions are deterministic and expose truncation
parameters so numerical error can be tested explicitly.
"""

from __future__ import annotations

from math import exp, log, pi, sqrt

import numpy as np

from quantxyz.pricing.black_scholes import black_scholes_price


def _validate(spot: float, strike: float, maturity: float, rate: float, volatility: float) -> None:
    if min(spot, strike, maturity, volatility) <= 0 or not np.isfinite(rate):
        raise ValueError("spot, strike, maturity, and volatility must be positive")


def log_price_characteristic(
    frequency: np.ndarray | float,
    *,
    spot: float,
    maturity: float,
    rate: float,
    volatility: float,
) -> np.ndarray:
    """Characteristic function of ``log(S_T)`` under Black--Scholes."""
    if spot <= 0 or maturity <= 0 or volatility <= 0 or not np.isfinite(rate):
        raise ValueError("spot, maturity, and volatility must be positive")
    u = np.asarray(frequency, dtype=complex)
    mean = log(spot) + (rate - 0.5 * volatility**2) * maturity
    variance = volatility**2 * maturity
    return np.exp(1j * u * mean - 0.5 * variance * u**2)


def carr_madan_call_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    *,
    damping: float = 1.5,
    upper_frequency: float = 250.0,
    points: int = 200_001,
) -> float:
    """Price a call by the damped Carr--Madan Fourier integral."""
    _validate(spot, strike, maturity, rate, volatility)
    if damping <= 0 or upper_frequency <= 0 or points < 100:
        raise ValueError("damping and upper_frequency must be positive; points must be large")
    frequency = np.linspace(0.0, upper_frequency, points)
    shifted = frequency - 1j * (damping + 1.0)
    characteristic = log_price_characteristic(
        shifted, spot=spot, maturity=maturity, rate=rate, volatility=volatility
    )
    denominator = damping**2 + damping - frequency**2 + 1j * (2 * damping + 1) * frequency
    transformed = np.exp(-rate * maturity) * characteristic / denominator
    log_strike = log(strike)
    integrand = np.real(np.exp(-1j * frequency * log_strike) * transformed)
    value = exp(-damping * log_strike) * np.trapezoid(integrand, frequency) / pi
    return float(max(value, 0.0))


def cos_call_price(
    spot: float,
    strike: float,
    maturity: float,
    rate: float,
    volatility: float,
    *,
    terms: int = 256,
    cumulant_width: float = 10.0,
    quadrature_points: int = 20_001,
) -> float:
    """Price a call with density recovery on a cumulant-based COS interval."""
    _validate(spot, strike, maturity, rate, volatility)
    if terms < 8 or cumulant_width <= 0 or quadrature_points < 1000:
        raise ValueError("terms, cumulant_width, and quadrature_points are too small")
    mean = log(spot) + (rate - 0.5 * volatility**2) * maturity
    std = volatility * sqrt(maturity)
    left, right = mean - cumulant_width * std, mean + cumulant_width * std
    index = np.arange(terms)
    frequencies = index * pi / (right - left)
    characteristic = log_price_characteristic(
        frequencies, spot=spot, maturity=maturity, rate=rate, volatility=volatility
    )
    phase = np.exp(-1j * frequencies * left)
    density_coefficients = (2.0 / (right - left)) * np.real(characteristic * phase)
    density_coefficients[0] *= 0.5
    grid = np.linspace(left, right, quadrature_points)
    payoff = np.maximum(np.exp(grid) - strike, 0.0)
    basis = np.cos(frequencies[:, None] * (grid[None, :] - left))
    payoff_coefficients = np.trapezoid(payoff[None, :] * basis, grid, axis=1)
    value = exp(-rate * maturity) * float(density_coefficients @ payoff_coefficients)
    return float(max(value, 0.0))


def bsm_fourier_error(
    spot: float, strike: float, maturity: float, rate: float, volatility: float
) -> tuple[float, float]:
    """Return Carr--Madan and COS absolute errors against analytical BSM."""
    reference = black_scholes_price(spot, strike, maturity, rate, volatility, "call")
    carr = carr_madan_call_price(spot, strike, maturity, rate, volatility)
    cos = cos_call_price(spot, strike, maturity, rate, volatility)
    return abs(carr - reference), abs(cos - reference)
