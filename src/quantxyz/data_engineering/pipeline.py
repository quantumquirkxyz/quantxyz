"""Small deterministic point-in-time pipeline used by research fixtures."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import replace
from datetime import datetime

from .contracts import MarketEvent, deterministic_dataset_hash, normalize_utc


def _observation_payload(event: MarketEvent) -> tuple[object, ...]:
    """Return fields that define an observation, excluding derived identity."""
    return (
        event.event_time,
        event.available_at,
        event.ingested_at,
        event.source,
        event.instrument_id,
        event.venue,
        event.currency,
        event.unit,
        event.revision,
        event.value,
        event.dataset_hash,
    )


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


def deduplicate_events(
    events: Iterable[MarketEvent], *, source_priority: Mapping[str, int] | None = None
) -> list[MarketEvent]:
    """Select one event using explicit source precedence and revision ordering."""
    priorities = source_priority or {}
    selected: dict[tuple[str, str, datetime], MarketEvent] = {}
    for event in events:
        key = (event.instrument_id, event.venue, event.event_time)
        previous = selected.get(key)
        if previous is None:
            selected[key] = event
            continue
        current_rank = (priorities.get(event.source, 0), event.revision, event.source)
        previous_rank = (priorities.get(previous.source, 0), previous.revision, previous.source)
        # Exact duplicates are harmless; source is used only as a stable
        # tie-breaker so the selected provenance is input-order independent.
        if current_rank[:2] == previous_rank[:2] and _observation_payload(
            event
        ) != _observation_payload(previous):
            raise ValueError(f"conflicting observations with equal precedence for {key}")
        if current_rank > previous_rank:
            selected[key] = event
    return sorted(
        selected.values(), key=lambda item: (item.event_time, item.instrument_id, item.venue)
    )


def point_in_time_snapshot(
    events: Iterable[MarketEvent], decision_time: datetime
) -> list[MarketEvent]:
    """Return the latest *observable* revision at ``decision_time``.

    Visibility must be applied before revision selection. Otherwise a future
    correction could hide an older revision available at the decision time.
    """
    normalized = normalize_events(events)
    if decision_time.tzinfo is None or decision_time.utcoffset() is None:
        raise ValueError("decision_time must be timezone-aware")
    observable = [event for event in normalized if event.available_before(decision_time)]
    snapshot = deduplicate_events(observable)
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
