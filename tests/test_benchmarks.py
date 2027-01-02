from __future__ import annotations

import json

import pytest

from quantxyz.benchmarks import (
    BenchmarkConfig,
    RegressionPolicy,
    compare_results,
    run_benchmark,
)


def _result(*, repetitions: int = 5, duration: float = 1.0):
    ticks = iter(value for _ in range(repetitions) for value in (0.0, duration))
    config = BenchmarkConfig(
        name="fixture",
        commit_sha="abc123",
        workload={"events": 10, "orders": 2},
        warmups=1,
        repetitions=repetitions,
    )
    return run_benchmark(config, lambda: None, clock=lambda: next(ticks))


def test_benchmark_warmups_are_not_measured_and_artifact_is_serializable() -> None:
    result = _result(repetitions=3, duration=0.25)
    assert result.elapsed_seconds == (0.25, 0.25, 0.25)
    artifact = result.to_dict()
    json.dumps(artifact)
    assert artifact["config"]["config_hash"] == result.config.config_hash
    assert artifact["summary"]["sample_count"] == 3
    restored = type(result).from_dict(artifact)
    assert restored.elapsed_seconds == result.elapsed_seconds
    assert restored.config.config_hash == result.config.config_hash


def test_benchmark_rejects_invalid_configuration() -> None:
    with pytest.raises(ValueError):
        BenchmarkConfig("", "abc", {})
    with pytest.raises(ValueError):
        BenchmarkConfig("fixture", "abc", {}, repetitions=0)
    with pytest.raises(ValueError):
        BenchmarkConfig("fixture", "abc", {"value": float("nan")})


def test_benchmark_cleans_up_memory_tracing_when_memory_pass_fails() -> None:
    import tracemalloc

    calls = 0

    def workload() -> None:
        nonlocal calls
        calls += 1
        if calls == 2:
            raise RuntimeError("allocation pass failed")

    with pytest.raises(RuntimeError, match="allocation pass failed"):
        run_benchmark(BenchmarkConfig("fixture", "abc", {}, warmups=0, repetitions=1), workload)
    assert not tracemalloc.is_tracing()


def test_comparison_distinguishes_confirmed_and_suspected_regressions() -> None:
    baseline = _result(repetitions=5, duration=1.0)
    current = _result(repetitions=5, duration=1.2)
    policy = RegressionPolicy("median_seconds", relative_threshold=0.1, minimum_samples=5)
    comparison = compare_results(current, baseline, policy)
    assert comparison.status == "confirmed_regression"

    short_current = _result(repetitions=2, duration=1.2)
    short_comparison = compare_results(short_current, baseline, policy)
    assert short_comparison.status == "suspected_regression"


def test_comparison_rejects_different_workloads() -> None:
    baseline = _result()
    other_config = BenchmarkConfig("fixture", "abc123", {"events": 11, "orders": 2}, repetitions=5)
    ticks = iter((0.0, 1.0) * 5)
    current = run_benchmark(other_config, lambda: None, clock=lambda: next(ticks))
    result = compare_results(current, baseline, RegressionPolicy("median_seconds", 0.1))
    assert result.status == "infrastructure_failure"


def test_comparison_rejects_different_environments() -> None:
    baseline = _result()
    current = _result()
    current = type(current)(
        current.config,
        current.elapsed_seconds,
        current.peak_memory_bytes,
        {**current.environment, "python": "different"},
    )
    result = compare_results(current, baseline, RegressionPolicy("median_seconds", 0.1))
    assert result.status == "infrastructure_failure"
