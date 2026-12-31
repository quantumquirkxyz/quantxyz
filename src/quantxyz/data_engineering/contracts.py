"""Point-in-time dataset contracts for reproducible quantitative research."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from hashlib import sha256
from typing import Any

REQUIRED_COLUMNS = (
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


@dataclass(frozen=True)
class MarketEvent:
    event_time: datetime
    available_at: datetime
    ingested_at: datetime
    source: str
    instrument_id: str
    venue: str
    currency: str
    unit: str
    revision: int
    value: float
    dataset_hash: str

    def __post_init__(self) -> None:
        for name in ("event_time", "available_at", "ingested_at"):
            value = getattr(self, name)
            if value.tzinfo is None or value.utcoffset() is None:
                raise ValueError(f"{name} must be timezone-aware")
        if self.event_time > self.available_at:
            raise ValueError("event_time cannot be after available_at")
        if self.available_at > self.ingested_at:
            raise ValueError("available_at cannot be after ingested_at")
        if self.revision < 0:
            raise ValueError("revision must be non-negative")
        if not self.dataset_hash:
            raise ValueError("dataset_hash is required")

    def available_before(self, decision_time: datetime) -> bool:
        """Return whether this event was observable at the decision timestamp."""
        if decision_time.tzinfo is None or decision_time.utcoffset() is None:
            raise ValueError("decision_time must be timezone-aware")
        return self.available_at <= decision_time


def normalize_utc(value: datetime) -> datetime:
    """Normalize an aware timestamp to UTC and reject naive timestamps."""
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("timestamps must be timezone-aware")
    return value.astimezone(UTC)


def validate_schema(row: Mapping[str, Any]) -> None:
    """Validate mandatory point-in-time fields before feature generation."""
    missing = [column for column in REQUIRED_COLUMNS if column not in row]
    if missing:
        raise ValueError(f"missing required columns: {missing}")
    if not isinstance(row["revision"], int) or isinstance(row["revision"], bool):
        raise TypeError("revision must be an integer")
    if row["revision"] < 0:
        raise ValueError("revision must be non-negative")


def deterministic_dataset_hash(rows: list[Mapping[str, Any]]) -> str:
    """Hash a canonical row representation for deterministic replay."""
    encoded_rows = [
        "|".join(f"{key}={row[key]}" for key in sorted(row)) for row in rows
    ]
    canonical = "\n".join(sorted(encoded_rows)).encode("utf-8")
    return sha256(canonical).hexdigest()
