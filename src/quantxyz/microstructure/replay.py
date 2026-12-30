"""Deterministic snapshot/delta replay with explicit data-quality policies."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Literal, TypeAlias

from .order_book import BookDelta, BookSnapshot, BookView, OrderBook

GapPolicy = Literal["raise", "skip_until_snapshot"]
DuplicatePolicy = Literal["ignore", "raise"]
StalePolicy = Literal["ignore", "raise"]
CrossedPolicy = Literal["ignore", "raise"]
BookEvent: TypeAlias = BookSnapshot | BookDelta


@dataclass(frozen=True, slots=True)
class ReplayObservation:
    sequence: int
    status: Literal["accepted", "duplicate", "stale", "gap", "crossed"]
    view: BookView | None
    detail: str = ""


@dataclass(frozen=True, slots=True)
class ReplayReport:
    observations: tuple[ReplayObservation, ...]
    accepted_events: int
    duplicate_events: int
    stale_events: int
    sequence_gaps: tuple[tuple[int, int], ...]
    crossed_events: int
    final_view: BookView | None
    levels: dict[str, tuple[tuple[float, float], ...]]

    @property
    def is_valid(self) -> bool:
        return not self.sequence_gaps and self.crossed_events == 0


def replay(
    events: tuple[BookEvent, ...] | list[BookEvent],
    *,
    gap_policy: GapPolicy = "raise",
    duplicate_policy: DuplicatePolicy = "ignore",
    stale_policy: StalePolicy = "raise",
    crossed_policy: CrossedPolicy = "raise",
) -> ReplayReport:
    """Replay an ordered synthetic stream into a deterministic price-level book.

    Snapshots establish a new authoritative baseline and may jump across
    sequence ranges. Deltas must be contiguous after the first accepted event.
    Sequence gaps are reported as (expected, received). A gap with
    skip_until_snapshot rejects subsequent deltas until a snapshot arrives.

    Stale timestamps are never applied. Duplicate sequence numbers are never
    applied. A crossed book is rejected when crossed_policy='raise' and
    retained as an observation when crossed_policy='ignore'.
    """

    if gap_policy not in ("raise", "skip_until_snapshot"):
        raise ValueError("unsupported gap_policy")
    if duplicate_policy not in ("ignore", "raise"):
        raise ValueError("unsupported duplicate_policy")
    if stale_policy not in ("ignore", "raise"):
        raise ValueError("unsupported stale_policy")
    if crossed_policy not in ("ignore", "raise"):
        raise ValueError("unsupported crossed_policy")

    book = OrderBook()
    observations: list[ReplayObservation] = []
    gaps: list[tuple[int, int]] = []
    duplicate_events = 0
    stale_events = 0
    crossed_events = 0
    accepted_events = 0
    awaiting_snapshot = False

    for event in events:
        last_sequence = book.last_sequence
        last_time = book.last_event_time

        if last_time is not None and event.event_time < last_time:
            stale_events += 1
            observation = ReplayObservation(event.sequence, "stale", None, "event-time regressed")
            observations.append(observation)
            if stale_policy == "raise":
                raise ValueError(observation.detail)
            continue

        if last_sequence is not None and event.sequence == last_sequence:
            duplicate_events += 1
            observation = ReplayObservation(
                event.sequence, "duplicate", book.view(), "sequence repeated"
            )
            observations.append(observation)
            if duplicate_policy == "raise":
                raise ValueError(observation.detail)
            continue

        if isinstance(event, BookDelta) and awaiting_snapshot:
            observation = ReplayObservation(
                event.sequence, "gap", None, "delta rejected until a new snapshot"
            )
            observations.append(observation)
            if gap_policy == "raise":
                raise ValueError(observation.detail)
            gaps.append((last_sequence + 1 if last_sequence is not None else 0, event.sequence))
            continue

        if isinstance(event, BookDelta) and last_sequence is not None:
            expected = last_sequence + 1
            if event.sequence != expected:
                gaps.append((expected, event.sequence))
                observation = ReplayObservation(event.sequence, "gap", None, "non-contiguous delta")
                observations.append(observation)
                if gap_policy == "raise":
                    raise ValueError(observation.detail)
                awaiting_snapshot = True
                continue

        view = (
            book.apply_snapshot(event)
            if isinstance(event, BookSnapshot)
            else book.apply_delta(event)
        )
        awaiting_snapshot = False
        accepted_events += 1

        if view.crossed:
            crossed_events += 1
            observation = ReplayObservation(event.sequence, "crossed", view, "bid is not below ask")
            observations.append(observation)
            if crossed_policy == "raise":
                raise ValueError(observation.detail)
            continue

        observations.append(ReplayObservation(event.sequence, "accepted", view))

    final_view = book.view() if book.last_sequence is not None else None
    return ReplayReport(
        observations=tuple(observations),
        accepted_events=accepted_events,
        duplicate_events=duplicate_events,
        stale_events=stale_events,
        sequence_gaps=tuple(gaps),
        crossed_events=crossed_events,
        final_view=final_view,
        levels={
            "bid": tuple((x.price, x.size) for x in book.levels("bid")),
            "ask": tuple((x.price, x.size) for x in book.levels("ask")),
        },
    )


def utc_timestamp(seconds: int) -> datetime:
    """Return an explicit UTC timestamp for small synthetic fixtures."""

    return datetime.fromtimestamp(seconds, tz=UTC)
