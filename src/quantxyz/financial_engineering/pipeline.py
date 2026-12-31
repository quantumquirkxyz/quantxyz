"""Small executable evidence pipeline for valuation chains."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any

from .evidence import Evidence, Invariant

Calculation = Callable[[dict[str, Any]], dict[str, Any]]


def run_evidence_pipeline(
    steps: Iterable[tuple[str, Calculation, str, dict[str, Invariant], tuple[str, ...]]],
    inputs: dict[str, Any],
) -> tuple[Evidence, ...]:
    """Execute ordered calculations and return evidence for every step."""
    state = dict(inputs)
    evidence: list[Evidence] = []
    for name, calculation, units, invariants, test_ids in steps:
        output = calculation(dict(state))
        record = Evidence.build(name, state, output, units, invariants, test_ids)
        evidence.append(record)
        state.update(output)
    return tuple(evidence)
