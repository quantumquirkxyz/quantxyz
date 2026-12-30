"""Deterministic event replay helpers for research experiments."""

from __future__ import annotations

from collections.abc import Iterable


def cumulative_events(events: Iterable[float]) -> list[float]:
    """Return cumulative totals in input order without mutating the source."""
    total = 0.0
    result: list[float] = []
    for event in events:
        total += float(event)
        result.append(total)
    return result
