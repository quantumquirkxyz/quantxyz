"""Reproducible baseline benchmark for the research backtest engine.

This measures the current implementation; it is not a performance claim and
does not compare machines or authorize production execution.
"""

from __future__ import annotations

import argparse
import json
import platform
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

from quantxyz.backtesting import EventBacktestEngine, MarketEvent, ResearchOrder


def run_benchmark(event_count: int, order_count: int) -> dict[str, object]:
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
    started = time.perf_counter()
    result = EventBacktestEngine().run(events, orders)
    elapsed = time.perf_counter() - started
    return {
        "event_count": event_count,
        "order_count": order_count,
        "fill_count": len(result.fills),
        "unfilled_count": len(result.unfilled_order_ids),
        "elapsed_seconds": elapsed,
        "python": platform.python_version(),
        "engine": "quantxyz.backtesting.EventBacktestEngine",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--events", type=int, default=1_000)
    parser.add_argument("--orders", type=int, default=100)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = run_benchmark(args.events, args.orders)
    encoded = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
