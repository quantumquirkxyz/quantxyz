"""Turnover, liquidity-capacity, and deterministic stress diagnostics."""

from __future__ import annotations

import numpy as np


def capacity_diagnostics(
    weights: np.ndarray,
    average_daily_volume: np.ndarray,
    portfolio_value: float,
    *,
    participation_rate: float = 0.1,
) -> dict[str, float | list[float]]:
    """Estimate rebalance notional, participation, and liquidation days.

    This is a diagnostic, not a market-impact model. It assumes ADV is measured
    in currency units, uses absolute portfolio notionals, and ignores price
    impact, queue position, fees, and correlated liquidity shocks.
    """
    values = np.asarray(weights, dtype=float)
    adv = np.asarray(average_daily_volume, dtype=float)
    if values.ndim != 1 or adv.ndim != 1 or values.size == 0 or values.size != adv.size:
        raise ValueError("weights and average_daily_volume must be equal-length vectors")
    if not np.isfinite(values).all() or not np.isfinite(adv).all():
        raise ValueError("weights and average_daily_volume must be finite")
    if np.any(adv <= 0.0) or not np.isfinite(portfolio_value) or portfolio_value <= 0.0:
        raise ValueError("ADV and portfolio_value must be strictly positive")
    if not 0.0 < participation_rate <= 1.0:
        raise ValueError("participation_rate must lie in (0, 1]")
    notional = np.abs(values) * portfolio_value
    participation = notional / adv
    days = notional / (adv * participation_rate)
    bottleneck = int(np.argmax(days))
    return {
        "gross_notional": float(notional.sum()),
        "maximum_participation": float(participation.max()),
        "maximum_estimated_days": float(days.max()),
        "bottleneck_asset_index": float(bottleneck),
        "notional_by_asset": notional.tolist(),
        "participation_by_asset": participation.tolist(),
        "estimated_days_by_asset": days.tolist(),
    }
