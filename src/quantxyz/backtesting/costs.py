"""Vectorized return and transaction-cost accounting.

This module deliberately does not submit orders, connect to venues, or model
live execution. It provides a transparent research accounting layer only.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class BacktestResult:
    """Gross and net returns with an explicit cost series."""

    gross_returns: np.ndarray
    costs: np.ndarray
    net_returns: np.ndarray


def transaction_cost(
    notional: np.ndarray,
    *,
    commission_bps: float = 0.0,
    spread_bps: float = 0.0,
    slippage_bps: float = 0.0,
) -> np.ndarray:
    """Calculate non-negative costs from traded notional and basis-point rates."""
    values = np.asarray(notional, dtype=float)
    if values.ndim != 1 or not np.isfinite(values).all() or np.any(values < 0):
        raise ValueError("notional must be a finite, non-negative vector")
    rates = (commission_bps, spread_bps, slippage_bps)
    if any(rate < 0 or not np.isfinite(rate) for rate in rates):
        raise ValueError("cost rates must be finite and non-negative")
    return values * sum(rates) / 10_000.0


def cost_aware_returns(
    gross_returns: np.ndarray,
    notional: np.ndarray,
    *,
    commission_bps: float = 0.0,
    spread_bps: float = 0.0,
    slippage_bps: float = 0.0,
) -> BacktestResult:
    """Return gross, absolute costs, and net returns for aligned observations.

    ``notional`` is expressed in the same currency as the return P&L. The
    caller must define position sizing and does not infer fills or capacity.
    """
    gross = np.asarray(gross_returns, dtype=float)
    traded = np.asarray(notional, dtype=float)
    if gross.ndim != 1 or not np.isfinite(gross).all():
        raise ValueError("gross_returns must be a finite vector")
    if gross.shape != traded.shape:
        raise ValueError("gross_returns and notional must have equal shape")
    costs = transaction_cost(
        traded,
        commission_bps=commission_bps,
        spread_bps=spread_bps,
        slippage_bps=slippage_bps,
    )
    return BacktestResult(gross_returns=gross, costs=costs, net_returns=gross - costs)


def net_return(gross_return: float, turnover: float, cost_rate: float) -> float:
    """Return a scalar net return for compatibility with simple exercises."""
    if turnover < 0 or cost_rate < 0:
        raise ValueError("turnover and cost_rate must be non-negative")
    return gross_return - turnover * cost_rate
