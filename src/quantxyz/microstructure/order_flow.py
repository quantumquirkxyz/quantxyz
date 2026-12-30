"""Typed order-flow statistics for deterministic microstructure studies."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from .records import Quote, Trade


def signed_volume(trades: Sequence[Trade]) -> float:
    """Return buy volume minus sell volume in base units."""

    return sum(trade.quantity if trade.side == "buy" else -trade.quantity for trade in trades)


def volume_imbalance(trades: Sequence[Trade]) -> float:
    """Return signed volume divided by total volume, in ``[-1, 1]``."""

    total = sum(trade.quantity for trade in trades)
    if total <= 0:
        raise ValueError("at least one trade with positive quantity is required")
    return signed_volume(trades) / total


def order_flow_imbalance(previous: Quote, current: Quote) -> float:
    """Compute the Cont--Kukanov--Stoikov top-level OFI increment.

    Price improvements add displayed size, price deteriorations remove it,
    and unchanged prices contribute the size difference.  This is a
    top-of-book statistic, not a full-depth reconstruction.
    """

    bid = (
        current.bid_size
        if current.bid_price > previous.bid_price
        else -previous.bid_size
        if current.bid_price < previous.bid_price
        else current.bid_size - previous.bid_size
    )
    ask = (
        -current.ask_size
        if current.ask_price < previous.ask_price
        else previous.ask_size
        if current.ask_price > previous.ask_price
        else -(current.ask_size - previous.ask_size)
    )
    return bid + ask


@dataclass(frozen=True, slots=True)
class FlowSummary:
    """Auditable aggregation of a trade batch."""

    trade_count: int
    buy_volume: float
    sell_volume: float
    signed_volume: float
    imbalance: float


def summarize_flow(trades: Sequence[Trade]) -> FlowSummary:
    """Aggregate trade flow without changing event order."""

    buy = sum(trade.quantity for trade in trades if trade.side == "buy")
    sell = sum(trade.quantity for trade in trades if trade.side == "sell")
    total = buy + sell
    if total <= 0:
        raise ValueError("at least one trade with positive quantity is required")
    signed = buy - sell
    return FlowSummary(len(trades), buy, sell, signed, signed / total)
