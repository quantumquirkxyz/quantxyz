"""Validated event-time records for market-microstructure research."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from math import isfinite
from typing import Literal

Side = Literal["buy", "sell"]


def _validate_identity(venue: str, instrument: str, sequence: int) -> None:
    if not venue.strip() or not instrument.strip():
        raise ValueError("venue and instrument must be non-empty")
    if isinstance(sequence, bool) or not isinstance(sequence, int) or sequence < 0:
        raise ValueError("sequence must be a non-negative integer")


def _validate_event_time(event_time: datetime) -> None:
    if event_time.tzinfo is None or event_time.utcoffset() is None:
        raise ValueError("event_time must be timezone-aware")


@dataclass(frozen=True, slots=True)
class Trade:
    """A validated executed trade.

    ``price`` is expressed in quote-currency units per base unit and
    ``quantity`` in base units. ``event_time`` must include timezone data.
    """

    event_time: datetime
    sequence: int
    venue: str
    instrument: str
    price: float
    quantity: float
    side: Side

    def __post_init__(self) -> None:
        _validate_identity(self.venue, self.instrument, self.sequence)
        _validate_event_time(self.event_time)
        if not isfinite(self.price) or not isfinite(self.quantity):
            raise ValueError("price and quantity must be finite")
        if self.price <= 0 or self.quantity <= 0:
            raise ValueError("price and quantity must be positive")
        if self.side not in ("buy", "sell"):
            raise ValueError("side must be 'buy' or 'sell'")


@dataclass(frozen=True, slots=True)
class Quote:
    """A validated top-of-book quote snapshot."""

    event_time: datetime
    sequence: int
    venue: str
    instrument: str
    bid_price: float
    ask_price: float
    bid_size: float
    ask_size: float

    def __post_init__(self) -> None:
        _validate_identity(self.venue, self.instrument, self.sequence)
        _validate_event_time(self.event_time)
        numeric_fields = (self.bid_price, self.ask_price, self.bid_size, self.ask_size)
        if not all(isfinite(value) for value in numeric_fields):
            raise ValueError("quote prices and sizes must be finite")
        if self.bid_price <= 0 or self.ask_price <= 0:
            raise ValueError("bid_price and ask_price must be positive")
        if self.bid_price > self.ask_price:
            raise ValueError("bid_price cannot exceed ask_price")
        if self.bid_size < 0 or self.ask_size < 0:
            raise ValueError("bid_size and ask_size cannot be negative")
        if self.bid_size == 0 and self.ask_size == 0:
            raise ValueError("at least one quote size must be positive")
