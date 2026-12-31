"""Executable contract for falsifiable quantitative experiments."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass(frozen=True)
class ValidationContract:
    method: str
    purging: bool
    embargo: str

    def __post_init__(self) -> None:
        if self.method not in {"walk_forward", "purged_walk_forward", "nested_walk_forward"}:
            raise ValueError("validation.method must be a time-series validation method")
        if not self.embargo.strip():
            raise ValueError("validation.embargo must be non-empty")


@dataclass(frozen=True)
class ExperimentContract:
    hypothesis: str
    estimand: str
    universe: str
    data_cutoff: str
    features_available_at_decision_time: bool
    data_source: str
    allowed_transformations: tuple[str, ...]
    transaction_cost_model: str
    slippage_model: str
    latency_assumption: str
    survivorship_bias_check: str
    benchmark: str
    validation: ValidationContract
    multiple_testing_control: str
    capacity_limit: str
    stress_tests: tuple[str, ...]
    falsification_test: str
    failed_experiments_log: str
    target: str
    horizon: str
    dataset_hash: str
    code_revision: str
    config_hash: str
    seed: int
    primary_metric: str
    metric_direction: str
    artifact_path: str
    train_observations: int
    test_observations: int

    def __post_init__(self) -> None:
        text_fields = (
            "hypothesis",
            "estimand",
            "universe",
            "data_cutoff",
            "data_source",
            "transaction_cost_model",
            "slippage_model",
            "latency_assumption",
            "survivorship_bias_check",
            "benchmark",
            "multiple_testing_control",
            "capacity_limit",
            "falsification_test",
            "failed_experiments_log",
        )
        for field in text_fields:
            if not getattr(self, field).strip():
                raise ValueError(f"{field} must be non-empty")
        for field in (
            "target",
            "horizon",
            "dataset_hash",
            "code_revision",
            "config_hash",
            "primary_metric",
            "artifact_path",
        ):
            if not getattr(self, field).strip():
                raise ValueError(f"{field} must be non-empty")
        if self.metric_direction not in {"minimize", "maximize"}:
            raise ValueError("metric_direction must be minimize or maximize")
        if self.seed < 0:
            raise ValueError("seed must be non-negative")
        if self.train_observations <= 0 or self.test_observations <= 0:
            raise ValueError("train_observations and test_observations must be positive")
        try:
            parsed_cutoff = datetime.fromisoformat(self.data_cutoff)
        except ValueError as exc:
            raise ValueError("data_cutoff must be ISO-8601") from exc
        if parsed_cutoff.tzinfo is None or parsed_cutoff.utcoffset() is None:
            raise ValueError("data_cutoff must include a timezone")
        if not self.features_available_at_decision_time:
            raise ValueError("features must be available at the decision time")
        if not self.validation.purging:
            raise ValueError("time-dependent experiments require purging")
        if not self.stress_tests:
            raise ValueError("at least one stress test is required")

    @classmethod
    def from_mapping(cls, payload: dict[str, Any]) -> ExperimentContract:
        validation = payload.get("validation", {})
        features_available = payload["features_available_at_decision_time"]
        purging = validation["purging"]
        if not isinstance(features_available, bool) or not isinstance(purging, bool):
            raise TypeError("boolean experiment fields must be actual booleans")
        return cls(
            hypothesis=str(payload["hypothesis"]),
            estimand=str(payload["estimand"]),
            universe=str(payload["universe"]),
            data_cutoff=str(payload["data_cutoff"]),
            features_available_at_decision_time=features_available,
            data_source=str(payload["data_source"]),
            allowed_transformations=tuple(payload.get("allowed_transformations", [])),
            transaction_cost_model=str(payload["transaction_cost_model"]),
            slippage_model=str(payload["slippage_model"]),
            latency_assumption=str(payload["latency_assumption"]),
            survivorship_bias_check=str(payload["survivorship_bias_check"]),
            benchmark=str(payload["benchmark"]),
            validation=ValidationContract(
                method=str(validation["method"]),
                purging=purging,
                embargo=str(validation["embargo"]),
            ),
            multiple_testing_control=str(payload["multiple_testing_control"]),
            capacity_limit=str(payload["capacity_limit"]),
            stress_tests=tuple(payload.get("stress_tests", [])),
            falsification_test=str(payload["falsification_test"]),
            failed_experiments_log=str(payload["failed_experiments_log"]),
            target=str(payload["target"]),
            horizon=str(payload["horizon"]),
            dataset_hash=str(payload["dataset_hash"]),
            code_revision=str(payload["code_revision"]),
            config_hash=str(payload["config_hash"]),
            seed=int(payload["seed"]),
            primary_metric=str(payload["primary_metric"]),
            metric_direction=str(payload["metric_direction"]),
            artifact_path=str(payload["artifact_path"]),
            train_observations=int(payload["train_observations"]),
            test_observations=int(payload["test_observations"]),
        )
