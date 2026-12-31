"""Evidence objects for reproducible financial-engineering calculations."""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256
from typing import Any

Invariant = Callable[[dict[str, Any]], bool]


@dataclass(frozen=True)
class Evidence:
    """One auditable calculation result and the checks that support it."""

    step: str
    input_hash: str
    output: dict[str, Any]
    units: str
    invariant_names: tuple[str, ...]
    test_ids: tuple[str, ...]
    fingerprint: str

    @classmethod
    def build(
        cls,
        step: str,
        inputs: Any,
        output: dict[str, Any],
        units: str,
        invariants: dict[str, Invariant],
        test_ids: tuple[str, ...],
    ) -> Evidence:
        if not step.strip() or not units.strip() or not test_ids:
            raise ValueError("step, units, and test_ids are required")
        input_hash = _hash(inputs)
        for name, check in invariants.items():
            if not check(output):
                raise ValueError(f"invariant failed: {name}")
        payload = {
            "step": step,
            "input_hash": input_hash,
            "output": output,
            "units": units,
            "invariants": sorted(invariants),
            "test_ids": list(test_ids),
        }
        return cls(
            step=step,
            input_hash=input_hash,
            output=output,
            units=units,
            invariant_names=tuple(sorted(invariants)),
            test_ids=test_ids,
            fingerprint=_hash(payload),
        )


def _hash(value: Any) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)
    return sha256(encoded.encode("utf-8")).hexdigest()
