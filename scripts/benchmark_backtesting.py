"""Reproducible baseline benchmark for the research backtest engine.

This measures the current implementation; it is not a performance claim and
does not compare machines or authorize production execution.
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import UTC, datetime, timedelta
from pathlib import Path

from quantxyz.backtesting import EventBacktestEngine, MarketEvent, ResearchOrder
from quantxyz.benchmarks import (
    BenchmarkArtifact,
    BenchmarkConfig,
    BenchmarkResult,
    RegressionPolicy,
    compare_results,
    run_benchmark,
)


def run_backtest_benchmark(
    event_count: int,
    order_count: int,
    *,
    commit_sha: str,
    warmups: int = 2,
    repetitions: int = 7,
) -> BenchmarkArtifact:
    if event_count < 1 or order_count < 1:
        raise ValueError("event_count and order_count must be positive")
    start = datetime(2027, 1, 1, tzinfo=UTC)
    events = tuple(
        MarketEvent(start + timedelta(seconds=index), 100.0 + index % 7, 10.0, index)
        for index in range(event_count)
    )
    orders = tuple(
        ResearchOrder(f"order-{index}", start, "buy", 1.0, sequence=index)
        for index in range(order_count)
    )
    config = BenchmarkConfig(
        name="event_backtest",
        commit_sha=commit_sha,
        workload={
            "events": event_count,
            "orders": order_count,
            "engine": "quantxyz.backtesting.EventBacktestEngine",
            "available_quantity": 10.0,
        },
        warmups=warmups,
        repetitions=repetitions,
    )
    result = run_benchmark(config, lambda: EventBacktestEngine().run(events, orders))
    return BenchmarkArtifact.from_result(result)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--events", type=int, default=1_000)
    parser.add_argument("--orders", type=int, default=100)
    parser.add_argument("--warmups", type=int, default=2)
    parser.add_argument("--repetitions", type=int, default=7)
    parser.add_argument("--commit-sha", default=os.environ.get("GITHUB_SHA", "local-uncommitted"))
    parser.add_argument("--baseline", type=Path)
    parser.add_argument(
        "--comparison-metric",
        choices=("median_seconds", "p95_seconds", "median_peak_memory_bytes"),
        default="median_seconds",
    )
    parser.add_argument("--regression-threshold", type=float, default=0.10)
    parser.add_argument("--minimum-samples", type=int, default=5)
    parser.add_argument("--fail-on-confirmed-regression", action="store_true")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    artifact = run_backtest_benchmark(
        args.events,
        args.orders,
        commit_sha=args.commit_sha,
        warmups=args.warmups,
        repetitions=args.repetitions,
    )
    if args.baseline:
        baseline_payload = json.loads(args.baseline.read_text(encoding="utf-8"))
        baseline_result = BenchmarkResult.from_dict(baseline_payload["result"])
        comparison = compare_results(
            artifact.result,
            baseline_result,
            RegressionPolicy(
                args.comparison_metric,
                relative_threshold=args.regression_threshold,
                minimum_samples=args.minimum_samples,
            ),
        )
        artifact = BenchmarkArtifact(
            result=artifact.result,
            generated_at_utc=artifact.generated_at_utc,
            comparison=comparison,
        )
    encoded = json.dumps(artifact.to_dict(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    if (
        args.fail_on_confirmed_regression
        and artifact.comparison is not None
        and artifact.comparison.status == "confirmed_regression"
    ):
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
