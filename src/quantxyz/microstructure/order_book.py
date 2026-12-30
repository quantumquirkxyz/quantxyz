"""Deterministic limit-order-book state for synthetic market-data research.

The module intentionally models price levels as *absolute displayed size*.
It does not infer hidden liquidity, queue position, or venue-specific matching
rules. Those require a venue adapter and a documented data contract.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from math import isfinite
from typing import Literal

BookSide = Literal["bid", "ask"]


def _validate_time(value: datetime) -> None:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("event_time must be timezone-aware")


def _validate_level(side: BookSide, price: float, size: float) -> None:
    if side not in ("bid", "ask"):
        raise ValueError("side must be 'bid' or 'ask'")
    if not isfinite(price) or not isfinite(size) or price <= 0 or size < 0:
        raise ValueError("price must be positive and size must be finite and non-negative")


@dataclass(frozen=True, slots=True)
class BookLevel:
    price: float
    size: float

    def __post_init__(self) -> None:
        if not isfinite(self.price) or not isfinite(self.size):
            raise ValueError("price and size must be finite")
        if self.price <= 0 or self.size <= 0:
            raise ValueError("book levels require positive price and size")


@dataclass(frozen=True, slots=True)
class BookSnapshot:
    """Authoritative replacement of all displayed levels at a sequence."""

    event_time: datetime
    sequence: int
    bids: tuple[BookLevel, ...] = ()
    asks: tuple[BookLevel, ...] = ()

    def __post_init__(self) -> None:
        _validate_time(self.event_time)
        if (
            isinstance(self.sequence, bool)
            or not isinstance(self.sequence, int)
            or self.sequence < 0
        ):
            raise ValueError("sequence must be a non-negative integer")
        if len({level.price for level in self.bids}) != len(self.bids):
            raise ValueError("snapshot contains duplicate bid prices")
        if len({level.price for level in self.asks}) != len(self.asks):
            raise ValueError("snapshot contains duplicate ask prices")

    @classmethod
    def from_levels(
        cls,
        event_time: datetime,
        sequence: int,
        bids: tuple[tuple[float, float], ...] = (),
        asks: tuple[tuple[float, float], ...] = (),
    ) -> BookSnapshot:
        return cls(
            event_time,
            sequence,
            tuple(BookLevel(price, size) for price, size in bids),
            tuple(BookLevel(price, size) for price, size in asks),
        )


@dataclass(frozen=True, slots=True)
class BookDelta:
    """Absolute-size update for one displayed price level.

    A zero size deletes the level. Deltas are not interpreted as relative
    increments because that convention differs across venues.
    """

    event_time: datetime
    sequence: int
    side: BookSide
    price: float
    size: float

    def __post_init__(self) -> None:
        _validate_time(self.event_time)
        if (
            isinstance(self.sequence, bool)
            or not isinstance(self.sequence, int)
            or self.sequence < 0
        ):
            raise ValueError("sequence must be a non-negative integer")
        _validate_level(self.side, self.price, self.size)


@dataclass(frozen=True, slots=True)
class BookView:
    """Immutable top-level view emitted after an accepted event."""

    sequence: int
    event_time: datetime
    best_bid: BookLevel | None
    best_ask: BookLevel | None

    @property
    def crossed(self) -> bool:
        return (
            self.best_bid is not None
            and self.best_ask is not None
            and self.best_bid.price >= self.best_ask.price
        )


@dataclass
class OrderBook:
    """Mutable, deterministic two-sided price-level book."""

    _bids: dict[float, float] = field(default_factory=dict)
    _asks: dict[float, float] = field(default_factory=dict)
    last_sequence: int | None = None
    last_event_time: datetime | None = None

    def clear(self) -> None:
        self._bids.clear()
        self._asks.clear()

    def apply_snapshot(self, snapshot: BookSnapshot) -> BookView:
        self.clear()
        self._bids.update({level.price: level.size for level in snapshot.bids})
        self._asks.update({level.price: level.size for level in snapshot.asks})
        self.last_sequence = snapshot.sequence
        self.last_event_time = snapshot.event_time
        return self.view()

    def apply_delta(self, delta: BookDelta) -> BookView:
        levels = self._bids if delta.side == "bid" else self._asks
        if delta.size == 0:
            levels.pop(delta.price, None)
        else:
            levels[delta.price] = delta.size
        self.last_sequence = delta.sequence
        self.last_event_time = delta.event_time
        return self.view()

    def view(self) -> BookView:
        best_bid = (
            BookLevel(price, size) for price, size in sorted(self._bids.items(), reverse=True)
        )
        best_ask = (BookLevel(price, size) for price, size in sorted(self._asks.items()))
        return BookView(
            sequence=self.last_sequence if self.last_sequence is not None else -1,
            event_time=self.last_event_time
            if self.last_event_time is not None
            else datetime.fromtimestamp(0, tz=UTC),
            best_bid=next(best_bid, None),
            best_ask=next(best_ask, None),
        )

    def levels(self, side: BookSide) -> tuple[BookLevel, ...]:
        values = self._bids if side == "bid" else self._asks
        ordered = sorted(values.items(), reverse=side == "bid")
        return tuple(BookLevel(price, size) for price, size in ordered)
