from datetime import UTC, datetime, timedelta

import pytest

from quantxyz.data_engineering.contracts import (
    MarketEvent,
    deterministic_dataset_hash,
    normalize_utc,
    validate_schema,
)


def event() -> MarketEvent:
    start = datetime(2024, 1, 1, tzinfo=UTC)
    return MarketEvent(
        event_time=start,
        available_at=start + timedelta(minutes=1),
        ingested_at=start + timedelta(minutes=2),
        source="fixture",
        instrument_id="TEST",
        venue="synthetic",
        currency="USD",
        unit="price",
        revision=0,
        value=100.0,
        dataset_hash="abc",
    )


def test_event_contract_rejects_future_information() -> None:
    assert not event().available_before(datetime(2024, 1, 1, 0, 1, tzinfo=UTC))
    assert event().available_before(datetime(2024, 1, 1, 0, 2, tzinfo=UTC))
    assert not event().available_before(datetime(2024, 1, 1, 0, 0, 30, tzinfo=UTC))


def test_event_contract_rejects_naive_or_reversed_timestamps() -> None:
    with pytest.raises(ValueError, match="timezone-aware"):
        normalize_utc(datetime(2024, 1, 1))
    start = datetime(2024, 1, 1, tzinfo=UTC)
    with pytest.raises(ValueError, match="event_time"):
        MarketEvent(
            event_time=start + timedelta(minutes=2),
            available_at=start + timedelta(minutes=1),
            ingested_at=start + timedelta(minutes=3),
            source="fixture",
            instrument_id="TEST",
            venue="synthetic",
            currency="USD",
            unit="price",
            revision=0,
            value=100.0,
            dataset_hash="abc",
        )


def test_schema_and_hash_are_deterministic() -> None:
    row = {
        column: str(index)
        for index, column in enumerate(
            (
                "event_time",
                "available_at",
                "ingested_at",
                "source",
                "instrument_id",
                "venue",
                "currency",
                "unit",
                "revision",
                "dataset_hash",
            )
        )
    }
    row["revision"] = 0
    validate_schema(row)
    assert deterministic_dataset_hash([row]) == deterministic_dataset_hash([row.copy()])


def test_dataset_hash_is_independent_of_row_order() -> None:
    rows = [{"b": 2, "a": 1}, {"b": 4, "a": 3}]
    assert deterministic_dataset_hash(rows) == deterministic_dataset_hash(list(reversed(rows)))


def test_dataset_hash_preserves_mapping_key_types() -> None:
    assert deterministic_dataset_hash([{"mapping": {1: "integer"}}]) != deterministic_dataset_hash(
        [{"mapping": {"1": "integer"}}]
    )


def test_dataset_hash_rejects_ambiguous_mapping_key_types() -> None:
    with pytest.raises(TypeError, match="mapping keys"):
        deterministic_dataset_hash([{"mapping": {(1, 2): "unsupported"}}])


def test_schema_rejects_missing_columns() -> None:
    with pytest.raises(ValueError, match="missing required columns"):
        validate_schema({"revision": 0})
