"""Metadata contract for classifying quantitative research evidence."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from math import isfinite
from types import MappingProxyType
from typing import Literal

EvidenceLevel = Literal[
    "theoretical",
    "synthetic",
    "in_sample",
    "validation",
    "out_of_sample",
    "walk_forward",
    "independently_reproduced",
]

_EVIDENCE_LEVELS = {
    "theoretical",
    "synthetic",
    "in_sample",
    "validation",
    "out_of_sample",
    "walk_forward",
    "independently_reproduced",
}
_OUT_OF_SAMPLE_LEVELS = {"out_of_sample", "walk_forward", "independently_reproduced"}


@dataclass(frozen=True)
class ValidationArtifact:
    """Evidence metadata that must accompany an empirical research result.

    This class validates provenance and declared controls. It does not execute
    a backtest, certify a strategy, or infer statistical significance.
    """

    experiment_id: str
    dataset_id: str
    dataset_hash: str
    code_revision: str
    config_hash: str
    artifact_path: str
    evidence_level: EvidenceLevel
    primary_metric: str
    metrics: Mapping[str, float]
    temporal_method: str
    cost_model: str
    leakage_controls: frozenset[str]
    independent_reproduction_artifact: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "metrics", MappingProxyType(dict(self.metrics)))
        object.__setattr__(self, "leakage_controls", frozenset(self.leakage_controls))
        for field in (
            "experiment_id",
            "dataset_id",
            "dataset_hash",
            "code_revision",
            "config_hash",
            "artifact_path",
            "primary_metric",
            "temporal_method",
            "cost_model",
        ):
            if not getattr(self, field).strip():
                raise ValueError(f"{field} must be non-empty")
        if self.evidence_level not in _EVIDENCE_LEVELS:
            raise ValueError(f"unsupported evidence_level: {self.evidence_level}")
        if "point_in_time_features" not in self.leakage_controls:
            raise ValueError("leakage_controls must include point_in_time_features")
        if (
            self.evidence_level in _OUT_OF_SAMPLE_LEVELS
            and "untouched_test" not in self.leakage_controls
        ):
            raise ValueError("out-of-sample evidence requires an untouched_test control")
        if (
            self.evidence_level == "independently_reproduced"
            and not (self.independent_reproduction_artifact or "").strip()
        ):
            raise ValueError("independently_reproduced evidence requires a reproduction artifact")
        if not self.metrics:
            raise ValueError("metrics must contain at least one value")
        if any(not key.strip() or not isfinite(value) for key, value in self.metrics.items()):
            raise ValueError("metrics must contain finite values with non-empty names")
        if self.primary_metric not in self.metrics:
            raise ValueError("primary_metric must be present in metrics")

    def to_dict(self) -> dict[str, object]:
        """Return a detached, JSON-compatible representation."""

        return {
            "experiment_id": self.experiment_id,
            "dataset_id": self.dataset_id,
            "dataset_hash": self.dataset_hash,
            "code_revision": self.code_revision,
            "config_hash": self.config_hash,
            "artifact_path": self.artifact_path,
            "evidence_level": self.evidence_level,
            "primary_metric": self.primary_metric,
            "metrics": dict(self.metrics),
            "temporal_method": self.temporal_method,
            "cost_model": self.cost_model,
            "leakage_controls": sorted(self.leakage_controls),
            "independent_reproduction_artifact": self.independent_reproduction_artifact,
        }
