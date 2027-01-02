"""Small, dependency-free benchmark runner with provenance and comparison contracts."""

from __future__ import annotations

import json
import os
import platform
import statistics
import sys
import time
import tracemalloc
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from datetime import UTC, datetime
from importlib.metadata import PackageNotFoundError, version
from math import isfinite
from pathlib import Path
from typing import Any, Literal

ComparisonStatus = Literal[
    "informational",
    "suspected_regression",
    "confirmed_regression",
    "infrastructure_failure",
]


def _percentile(values: tuple[float, ...], probability: float) -> float:
    ordered = sorted(values)
    position = (len(ordered) - 1) * probability
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    weight = position - lower
    return ordered[lower] + weight * (ordered[upper] - ordered[lower])


def _canonical_json(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def _environment(commit_sha: str) -> dict[str, str]:
    try:
        package_version = version("quantxyz")
    except PackageNotFoundError:
        package_version = "uninstalled"
    return {
        "commit_sha": commit_sha,
        "python": sys.version.split()[0],
        "python_implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "machine": platform.machine(),
        "processor": platform.processor() or "unknown",
        "quantxyz_version": package_version,
        "ci": os.environ.get("CI", "false"),
    }


@dataclass(frozen=True)
class BenchmarkConfig:
    """Immutable workload and measurement configuration."""

    name: str
    commit_sha: str
    workload: Mapping[str, object]
    warmups: int = 2
    repetitions: int = 7

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("benchmark name must be non-empty")
        if not self.commit_sha.strip():
            raise ValueError("commit_sha must be non-empty")
        if self.warmups < 0 or self.repetitions < 1:
            raise ValueError("warmups must be non-negative and repetitions must be positive")
        try:
            _canonical_json(dict(self.workload))
        except (TypeError, ValueError) as exc:
            raise ValueError("workload must be JSON-serializable with finite numbers") from exc

    @property
    def config_hash(self) -> str:
        import hashlib

        payload = {
            "name": self.name,
            "commit_sha": self.commit_sha,
            "workload": dict(self.workload),
            "warmups": self.warmups,
            "repetitions": self.repetitions,
        }
        return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class BenchmarkResult:
    """Measured samples plus robust summaries and environment provenance."""

    config: BenchmarkConfig
    elapsed_seconds: tuple[float, ...]
    peak_memory_bytes: tuple[int, ...]
    environment: Mapping[str, str]

    def __post_init__(self) -> None:
        if len(self.elapsed_seconds) != len(self.peak_memory_bytes):
            raise ValueError("time and memory samples must have equal length")
        if not self.elapsed_seconds:
            raise ValueError("at least one benchmark sample is required")
        if any(not isfinite(value) or value < 0.0 for value in self.elapsed_seconds):
            raise ValueError("elapsed samples must be finite and non-negative")
        if any(value < 0 for value in self.peak_memory_bytes):
            raise ValueError("memory samples must be non-negative")

    @property
    def median_seconds(self) -> float:
        return float(statistics.median(self.elapsed_seconds))

    @property
    def p95_seconds(self) -> float:
        return float(_percentile(self.elapsed_seconds, 0.95))

    @property
    def stdev_seconds(self) -> float:
        return (
            float(statistics.stdev(self.elapsed_seconds)) if len(self.elapsed_seconds) > 1 else 0.0
        )

    @property
    def median_peak_memory_bytes(self) -> float:
        return float(statistics.median(self.peak_memory_bytes))

    def to_dict(self) -> dict[str, object]:
        return {
            "config": {
                "name": self.config.name,
                "commit_sha": self.config.commit_sha,
                "workload": dict(self.config.workload),
                "warmups": self.config.warmups,
                "repetitions": self.config.repetitions,
                "config_hash": self.config.config_hash,
            },
            "environment": dict(self.environment),
            "samples": {
                "elapsed_seconds": list(self.elapsed_seconds),
                "peak_memory_bytes": list(self.peak_memory_bytes),
            },
            "summary": {
                "sample_count": len(self.elapsed_seconds),
                "median_seconds": self.median_seconds,
                "p95_seconds": self.p95_seconds,
                "stdev_seconds": self.stdev_seconds,
                "median_peak_memory_bytes": self.median_peak_memory_bytes,
            },
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> BenchmarkResult:
        config_payload = payload["config"]
        samples = payload["samples"]
        if not isinstance(config_payload, Mapping) or not isinstance(samples, Mapping):
            raise TypeError("benchmark result must contain config and samples mappings")
        config = BenchmarkConfig(
            name=str(config_payload["name"]),
            commit_sha=str(config_payload["commit_sha"]),
            workload=dict(config_payload["workload"]),
            warmups=int(config_payload["warmups"]),
            repetitions=int(config_payload["repetitions"]),
        )
        elapsed = tuple(float(value) for value in samples["elapsed_seconds"])
        memory = tuple(int(value) for value in samples["peak_memory_bytes"])
        environment = {str(key): str(value) for key, value in dict(payload["environment"]).items()}
        return cls(config, elapsed, memory, environment)


@dataclass(frozen=True)
class BenchmarkArtifact:
    """Serializable benchmark artifact with an explicit schema version."""

    result: BenchmarkResult
    generated_at_utc: str
    comparison: ComparisonResult | None = None

    @classmethod
    def from_result(cls, result: BenchmarkResult) -> BenchmarkArtifact:
        return cls(
            result=result,
            generated_at_utc=datetime.now(UTC).isoformat(),
        )

    def to_dict(self) -> dict[str, object]:
        payload: dict[str, object] = {
            "schema": "quantxyz.benchmark.v1",
            "generated_at_utc": self.generated_at_utc,
            "result": self.result.to_dict(),
        }
        if self.comparison is not None:
            payload["comparison"] = self.comparison.to_dict()
        return payload

    def write_json(self, path: Path) -> None:
        path.write_text(
            json.dumps(self.to_dict(), indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )


@dataclass(frozen=True)
class RegressionPolicy:
    """Explicit comparison policy; thresholds are never implicit."""

    metric: Literal["median_seconds", "p95_seconds", "median_peak_memory_bytes"]
    relative_threshold: float
    minimum_samples: int = 5

    def __post_init__(self) -> None:
        if not 0.0 <= self.relative_threshold:
            raise ValueError("relative_threshold must be non-negative")
        if self.minimum_samples < 1:
            raise ValueError("minimum_samples must be positive")


@dataclass(frozen=True)
class ComparisonResult:
    """Classification of a current result against a versioned baseline."""

    status: ComparisonStatus
    metric: str
    baseline_value: float | None
    current_value: float | None
    relative_change: float | None
    reason: str

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "metric": self.metric,
            "baseline_value": self.baseline_value,
            "current_value": self.current_value,
            "relative_change": self.relative_change,
            "reason": self.reason,
        }


def run_benchmark(
    config: BenchmarkConfig,
    workload: Callable[[], object],
    *,
    clock: Callable[[], float] = time.perf_counter,
) -> BenchmarkResult:
    """Warm up and measure a repeatable workload at a clean timing seam.

    Each repetition invokes the workload once for timing and once for the
    separate allocation pass. The callable must therefore be repeatable and
    free of externally visible side effects.
    """
    for _ in range(config.warmups):
        workload()
    elapsed: list[float] = []
    memory: list[int] = []
    for _ in range(config.repetitions):
        started = clock()
        workload()
        duration = clock() - started
        if not isfinite(duration) or duration < 0.0:
            raise ValueError("benchmark clock produced an invalid duration")
        was_tracing = tracemalloc.is_tracing()
        if was_tracing:
            tracemalloc.reset_peak()
        else:
            tracemalloc.start()
        try:
            workload()
            _, peak = tracemalloc.get_traced_memory()
        finally:
            if not was_tracing:
                tracemalloc.stop()
        elapsed.append(float(duration))
        memory.append(int(peak))
    return BenchmarkResult(
        config=config,
        elapsed_seconds=tuple(elapsed),
        peak_memory_bytes=tuple(memory),
        environment=_environment(config.commit_sha),
    )


def compare_results(
    current: BenchmarkResult,
    baseline: BenchmarkResult,
    policy: RegressionPolicy,
) -> ComparisonResult:
    """Compare one result without confusing noisy data with a confirmed regression."""
    if current.config.name != baseline.config.name:
        return ComparisonResult(
            "infrastructure_failure", policy.metric, None, None, None, "benchmark names differ"
        )
    if current.config.workload != baseline.config.workload:
        return ComparisonResult(
            "infrastructure_failure", policy.metric, None, None, None, "workloads differ"
        )
    comparable_environment_keys = (
        "python",
        "python_implementation",
        "platform",
        "machine",
        "quantxyz_version",
    )
    for key in comparable_environment_keys:
        if current.environment.get(key) != baseline.environment.get(key):
            return ComparisonResult(
                "infrastructure_failure",
                policy.metric,
                None,
                None,
                None,
                f"benchmark environments differ at {key}",
            )
    current_value = float(getattr(current, policy.metric))
    baseline_value = float(getattr(baseline, policy.metric))
    if baseline_value <= 0.0 or not isfinite(baseline_value):
        return ComparisonResult(
            "infrastructure_failure",
            policy.metric,
            baseline_value,
            current_value,
            None,
            "baseline metric is not positive and finite",
        )
    relative_change = (current_value - baseline_value) / baseline_value
    enough_samples = (
        min(len(current.elapsed_seconds), len(baseline.elapsed_seconds)) >= policy.minimum_samples
    )
    if relative_change > policy.relative_threshold and enough_samples:
        status: ComparisonStatus = "confirmed_regression"
        reason = "relative increase exceeds policy threshold with sufficient samples"
    elif relative_change > policy.relative_threshold:
        status = "suspected_regression"
        reason = "relative increase exceeds threshold but sample count is insufficient"
    else:
        status = "informational"
        reason = "relative change is within the declared policy threshold"
    return ComparisonResult(
        status,
        policy.metric,
        baseline_value,
        current_value,
        relative_change,
        reason,
    )
