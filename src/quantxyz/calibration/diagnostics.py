"""Small, model-agnostic calibration diagnostics.

These metrics quantify fit error only.  They do not establish that a model is
identified, arbitrage-free, stable out of sample, or economically useful.
"""

from __future__ import annotations

import numpy as np

from quantxyz.pricing import implied_volatility
from quantxyz.volatility_surfaces import GridVolatilitySurface


def calibration_diagnostics(observed: np.ndarray, fitted: np.ndarray) -> dict[str, float]:
    """Return residual, absolute-error, and relative-error summaries.

    ``observed`` and ``fitted`` must be finite, equal-length vectors. Relative
    errors are calculated only on non-zero observations; the count is exposed
    so a caller can detect a sparse denominator.
    """
    actual = np.asarray(observed, dtype=float)
    prediction = np.asarray(fitted, dtype=float)
    if (
        actual.ndim != 1
        or prediction.ndim != 1
        or actual.size != prediction.size
        or actual.size == 0
    ):
        raise ValueError("observed and fitted must be non-empty equal-length vectors")
    if not np.isfinite(actual).all() or not np.isfinite(prediction).all():
        raise ValueError("observed and fitted must contain only finite values")
    residual = prediction - actual
    nonzero = actual != 0.0
    relative = np.abs(residual[nonzero] / actual[nonzero])
    return {
        "count": float(actual.size),
        "mean_error": float(residual.mean()),
        "mae": float(np.abs(residual).mean()),
        "rmse": float(np.sqrt(np.mean(residual**2))),
        "max_absolute_error": float(np.abs(residual).max()),
        "relative_mae": float(relative.mean()) if relative.size else float("nan"),
        "relative_observation_count": float(relative.size),
    }


def calibrate_implied_volatility_grid(
    observed_prices: tuple[tuple[float, ...], ...],
    *,
    spot: float,
    maturities: tuple[float, ...],
    strikes: tuple[float, ...],
    rate: float,
    option: str = "call",
    dividend_yield: float = 0.0,
    lower: float = 1e-8,
    upper: float = 5.0,
) -> GridVolatilitySurface:
    """Invert a rectangular option-price grid without smoothing or extrapolation."""
    if len(observed_prices) != len(maturities) or any(
        len(row) != len(strikes) for row in observed_prices
    ):
        raise ValueError("observed_prices must match the maturity/strike grid")
    values: list[tuple[float, ...]] = []
    for maturity, row in zip(maturities, observed_prices):
        calibrated: list[float] = []
        for strike, market_price in zip(strikes, row):
            try:
                calibrated.append(
                    implied_volatility(
                        market_price,
                        spot,
                        strike,
                        maturity,
                        rate,
                        option,
                        dividend_yield,
                        lower,
                        upper,
                    )
                )
            except (RuntimeError, ValueError) as exc:
                raise ValueError(
                    f"cannot calibrate quote at maturity={maturity}, strike={strike}: {exc}"
                ) from exc
        values.append(tuple(calibrated))
    return GridVolatilitySurface(maturities, strikes, tuple(values))
