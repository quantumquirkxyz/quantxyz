"""Ordering checks for event-time market-data streams."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime
from typing import TypeAlias

from .records import Quote, Trade

MarketEvent: TypeAlias = Trade | Quote


def validate_chronological(events: Sequence[MarketEvent]) -> None:
    """Validate nondecreasing event time and strictly increasing sequence.

    The function deliberately does not sort or repair data. A sequence
    violation is a data-quality failure that must be logged by the ingestion
    layer rather than silently hidden.
    """

    previous_time: datetime | None = None
    previous_sequence: int | None = None
    for event in events:
        if previous_time is not None and event.event_time < previous_time:
            raise ValueError("market events are not in nondecreasing event-time order")
        if previous_sequence is not None and event.sequence <= previous_sequence:
            raise ValueError("market event sequences must be strictly increasing")
        previous_time = event.event_time
        previous_sequence = event.sequence
