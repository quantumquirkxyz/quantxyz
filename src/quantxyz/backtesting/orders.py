"""Typed research-order intents for the event-driven backtest engine.

This module models order intent only. It never submits orders or stores credentials.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from math import isfinite
from typing import Literal

Side = Literal["buy", "sell"]
OrderType = Literal["market", "limit"]


@dataclass(frozen=True)
class ResearchOrder:
    """An order intent with an explicit activation latency."""

    order_id: str
    timestamp: datetime
    side: Side
    quantity: float
    order_type: OrderType = "market"
    limit_price: float | None = None
    latency: timedelta = timedelta(0)
    priority: int = 0
    sequence: int | None = None

    def __post_init__(self) -> None:
        if not self.order_id:
            raise ValueError("order_id must be non-empty")
        if self.timestamp.tzinfo is None:
            raise ValueError("timestamp must be timezone-aware")
        if self.side not in ("buy", "sell"):
            raise ValueError("side must be 'buy' or 'sell'")
        if not isfinite(self.quantity) or self.quantity <= 0:
            raise ValueError("quantity must be positive")
        if self.order_type not in ("market", "limit"):
            raise ValueError("order_type must be 'market' or 'limit'")
        if self.order_type == "limit" and (
            self.limit_price is None or not isfinite(self.limit_price) or self.limit_price <= 0
        ):
            raise ValueError("limit orders require a positive limit_price")
        if self.latency.total_seconds() < 0:
            raise ValueError("latency must be non-negative")
        if not isinstance(self.priority, int) or isinstance(self.priority, bool):
            raise TypeError("priority must be an integer")
        if self.sequence is not None and (not isinstance(self.sequence, int) or self.sequence < 0):
            raise ValueError("sequence must be a non-negative integer or None")

    @property
    def activation_time(self) -> datetime:
        """Earliest event time at which the order can be filled."""
        return self.timestamp + self.latency

    def is_marketable(self, price: float) -> bool:
        """Whether a market snapshot price satisfies this order's limit."""
        if not isfinite(price) or price <= 0:
            raise ValueError("price must be positive")
        if self.order_type == "market":
            return True
        assert self.limit_price is not None
        return price <= self.limit_price if self.side == "buy" else price >= self.limit_price
