"""Typed objects for a reproducible capstone experiment protocol."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from hashlib import sha256


@dataclass(frozen=True, slots=True)
class ExperimentProtocol:
    """Minimal preregistration record for a deterministic research run."""

    question: str
    hypothesis: str
    data_manifest_sha256: str
    seed: int
    metric: str

    def validate(self) -> None:
        if not self.question.strip() or not self.hypothesis.strip() or not self.metric.strip():
            raise ValueError("question, hypothesis, and metric are required")
        if len(self.data_manifest_sha256) != 64:
            raise ValueError("data_manifest_sha256 must be a SHA-256 hex digest")
        int(self.data_manifest_sha256, 16)
        if self.seed < 0:
            raise ValueError("seed must be non-negative")

    def fingerprint(self) -> str:
        self.validate()
        payload = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return sha256(payload.encode()).hexdigest()
