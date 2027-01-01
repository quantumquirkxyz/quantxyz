from datetime import UTC, datetime, timedelta

import pytest

from quantxyz.data_engineering.contracts import MarketEvent
from quantxyz.data_engineering.pipeline import (
    deduplicate_events,
    normalize_events,
    point_in_time_snapshot,
)


def make_event(
    minutes: int, available: int, revision: int = 0, value: float = 100.0
) -> MarketEvent:
    start = datetime(2024, 1, 1, tzinfo=UTC)
    return MarketEvent(
        event_time=start + timedelta(minutes=minutes),
        available_at=start + timedelta(minutes=available),
        ingested_at=start + timedelta(minutes=available + 1),
        source="fixture",
        instrument_id="TEST",
        venue="synthetic",
        currency="USD",
        unit="price",
        revision=revision,
        value=value,
        dataset_hash="raw",
    )


def test_pipeline_deduplicates_by_latest_revision() -> None:
    events = [make_event(1, 2, 0), make_event(1, 3, 1, 101.0)]
    result = deduplicate_events(normalize_events(events))
    assert len(result) == 1
    assert result[0].revision == 1
    assert result[0].value == 101.0


def test_snapshot_excludes_late_arriving_information() -> None:
    events = [make_event(1, 2), make_event(2, 5)]
    decision = datetime(2024, 1, 1, 0, 3, tzinfo=UTC)
    result = point_in_time_snapshot(events, decision)
    assert len(result) == 1
    assert result[0].event_time.minute == 1
    assert result[0].dataset_hash != "raw"


def test_snapshot_keeps_visible_revision_when_correction_is_future_dated() -> None:
    events = [
        make_event(1, 1, revision=0, value=100.0),
        make_event(1, 5, revision=1, value=101.0),
    ]
    decision = datetime(2024, 1, 1, 0, 3, tzinfo=UTC)

    result = point_in_time_snapshot(events, decision)

    assert len(result) == 1
    assert result[0].revision == 0
    assert result[0].value == 100.0


def test_snapshot_is_deterministic_and_rejects_naive_decision_time() -> None:
    events = [make_event(1, 2)]
    decision = datetime(2024, 1, 1, 0, 3, tzinfo=UTC)
    first = point_in_time_snapshot(events, decision)
    second = point_in_time_snapshot(list(reversed(events)), decision)
    assert first == second
    with pytest.raises(ValueError, match="timezone-aware"):
        point_in_time_snapshot(events, datetime(2024, 1, 1, 0, 3))


def test_equal_precedence_metadata_conflict_is_rejected() -> None:
    first = make_event(1, 2, value=100.0)
    conflicting = MarketEvent(
        event_time=first.event_time,
        available_at=first.available_at,
        ingested_at=first.ingested_at,
        source=first.source,
        instrument_id=first.instrument_id,
        venue=first.venue,
        currency="EUR",
        unit=first.unit,
        revision=first.revision,
        value=first.value,
        dataset_hash="other",
    )
    with pytest.raises(ValueError, match="conflicting observations"):
        deduplicate_events([first, conflicting])


def test_deduplication_is_independent_of_input_order() -> None:
    first = make_event(1, 2, revision=0, value=100.0)
    second = make_event(1, 3, revision=1, value=101.0)
    assert deduplicate_events([first, second]) == deduplicate_events([second, first])
