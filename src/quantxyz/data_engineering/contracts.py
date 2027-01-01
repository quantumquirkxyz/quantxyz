"""Point-in-time dataset contracts for reproducible quantitative research."""

from __future__ import annotations

import json
import math
from collections.abc import Mapping, Sequence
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
        if not all(
            isinstance(value, str) and value.strip()
            for value in (self.source, self.instrument_id, self.venue, self.currency, self.unit)
        ):
            raise ValueError("source and identifiers must be non-empty")
        if not math.isfinite(self.value):
            raise ValueError("value must be finite")
        if not self.dataset_hash:
            raise ValueError("dataset_hash is required")

    def available_before(self, decision_time: datetime) -> bool:
        """Return whether this event was observable at the decision timestamp."""
        if decision_time.tzinfo is None or decision_time.utcoffset() is None:
            raise ValueError("decision_time must be timezone-aware")
        return max(self.available_at, self.ingested_at) <= decision_time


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


def deterministic_dataset_hash(rows: Sequence[Mapping[str, Any]]) -> str:
    """Hash a canonical, type-aware representation for deterministic replay."""

    def canonical(value: Any) -> Any:
        if isinstance(value, datetime):
            return {"__type__": "datetime", "value": normalize_utc(value).isoformat()}
        if value is None or isinstance(value, (str, bool, int)):
            return value
        if isinstance(value, float):
            if not math.isfinite(value):
                raise ValueError("dataset values must contain finite floats")
            return {"__type__": "float", "value": value.hex()}
        if isinstance(value, Mapping):
            # JSON object keys are strings.  Serialising mapping keys directly
            # would therefore make ``1`` and ``"1"`` indistinguishable.  A
            # sorted sequence of typed key/value pairs preserves identity and
            # remains deterministic independently of insertion order.
            pairs = []
            for key, item in value.items():
                if isinstance(key, (Mapping, Sequence)) and not isinstance(
                    key, (str, bytes, bytearray)
                ):
                    raise TypeError("mapping keys must be scalar supported types")
                pairs.append([canonical(key), canonical(item)])
            pairs.sort(key=lambda pair: json.dumps(pair[0], sort_keys=True, separators=(",", ":")))
            return {"__type__": "mapping", "value": pairs}
        if isinstance(value, Sequence) and not isinstance(value, (bytes, bytearray, str)):
            return {"__type__": "sequence", "value": [canonical(item) for item in value]}
        raise TypeError(f"unsupported dataset value type: {type(value).__name__}")

    rows_value = [canonical(row) for row in rows]
    canonical_rows = sorted(
        rows_value,
        key=lambda row: json.dumps(row, sort_keys=True, separators=(",", ":")),
    )
    canonical_payload = {"schema": "quantxyz.dataset.v2", "rows": canonical_rows}
    payload = json.dumps(
        canonical_payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")
    return sha256(payload).hexdigest()
