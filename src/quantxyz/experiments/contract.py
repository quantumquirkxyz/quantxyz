"""Executable contract for falsifiable quantitative experiments."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ValidationContract:
    method: str
    purging: bool
    embargo: str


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
        if not self.features_available_at_decision_time:
            raise ValueError("features must be available at the decision time")
        if not self.validation.purging:
            raise ValueError("time-dependent experiments require purging")
        if not self.stress_tests:
            raise ValueError("at least one stress test is required")

    @classmethod
    def from_mapping(cls, payload: dict[str, Any]) -> ExperimentContract:
        validation = payload.get("validation", {})
        return cls(
            hypothesis=str(payload["hypothesis"]),
            estimand=str(payload["estimand"]),
            universe=str(payload["universe"]),
            data_cutoff=str(payload["data_cutoff"]),
            features_available_at_decision_time=bool(
                payload["features_available_at_decision_time"]
            ),
            data_source=str(payload["data_source"]),
            allowed_transformations=tuple(payload.get("allowed_transformations", [])),
            transaction_cost_model=str(payload["transaction_cost_model"]),
            slippage_model=str(payload["slippage_model"]),
            latency_assumption=str(payload["latency_assumption"]),
            survivorship_bias_check=str(payload["survivorship_bias_check"]),
            benchmark=str(payload["benchmark"]),
            validation=ValidationContract(
                method=str(validation["method"]),
                purging=bool(validation["purging"]),
                embargo=str(validation["embargo"]),
            ),
            multiple_testing_control=str(payload["multiple_testing_control"]),
            capacity_limit=str(payload["capacity_limit"]),
            stress_tests=tuple(payload.get("stress_tests", [])),
            falsification_test=str(payload["falsification_test"]),
            failed_experiments_log=str(payload["failed_experiments_log"]),
        )
