"""Small deterministic point-in-time pipeline used by research fixtures."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import replace
from datetime import datetime

from .contracts import MarketEvent, deterministic_dataset_hash, normalize_utc


def normalize_events(events: Iterable[MarketEvent]) -> list[MarketEvent]:
    """Normalize all event timestamps to UTC without changing event values."""
    return [
        replace(
            event,
            event_time=normalize_utc(event.event_time),
            available_at=normalize_utc(event.available_at),
            ingested_at=normalize_utc(event.ingested_at),
        )
        for event in events
    ]


def deduplicate_events(events: Iterable[MarketEvent]) -> list[MarketEvent]:
    """Keep the latest revision for each instrument, venue, and event time."""
    selected: dict[tuple[str, str, datetime], MarketEvent] = {}
    for event in events:
        key = (event.instrument_id, event.venue, event.event_time)
        previous = selected.get(key)
        if previous is None or event.revision > previous.revision:
            selected[key] = event
    return sorted(selected.values(), key=lambda item: (item.event_time, item.instrument_id))


def point_in_time_snapshot(
    events: Iterable[MarketEvent], decision_time: datetime
) -> list[MarketEvent]:
    """Return only records observable at ``decision_time`` after deduplication."""
    normalized = normalize_events(events)
    snapshot = [
        event for event in deduplicate_events(normalized) if event.available_before(decision_time)
    ]
    if not snapshot:
        return []
    rows = [
        {
            "event_time": event.event_time.isoformat(),
            "available_at": event.available_at.isoformat(),
            "ingested_at": event.ingested_at.isoformat(),
            "source": event.source,
            "instrument_id": event.instrument_id,
            "venue": event.venue,
            "currency": event.currency,
            "unit": event.unit,
            "revision": event.revision,
            "value": event.value,
        }
        for event in snapshot
    ]
    dataset_hash = deterministic_dataset_hash(rows)
    return [replace(event, dataset_hash=dataset_hash) for event in snapshot]
