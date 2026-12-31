"""Generate and validate learner-facing curriculum tables from the DAG."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "lectures" / "learning-graph.yaml"
START = "<!-- curriculum-index:start -->"
END = "<!-- curriculum-index:end -->"

ROOT_PURPOSES = {
    "T00": "Python, data, compounding, plots, and reproducible experiments",
    "T01": "Algebra, calculus, linear algebra, analysis, and optimization",
    "T02": "Probability, inference, dependence, and uncertainty",
    "T03": "Brownian motion, martingales, Itô calculus, and SDEs",
    "T04": "Stability, Monte Carlo, PDEs, solvers, and calibration",
    "T05": "Orders, quotes, spreads, liquidity, impact, and execution",
    "T06": "No-arbitrage, options, Greeks, surfaces, and hedging",
    "T07": "Curves, duration, short rates, and credit risk",
    "T08": "Stationarity, ARIMA, GARCH, cointegration, and forecasting",
    "T09": "Factors, leakage control, validation, and ML",
    "T10": "Allocation, risk, costs, capacity, and diagnostics",
    "T11": "Perpetuals, AMMs, on-chain risk, and MEV",
    "T12": "Data contracts, provenance, testing, and publication",
    "T13": "Integrated studies and clean-room reproduction",
}

LECTURE_SCOPES = {
    "T00": "Finance vocabulary, compounding, Python, data, notebooks",
    "T01": "Calculus, linear algebra, analysis, optimization",
    "T02": "Probability spaces, estimation, inference, dependence",
    "T03": "Brownian motion, Itô calculus, SDEs, martingales",
    "T04": "Error, Monte Carlo, PDEs, solvers, calibration",
    "T05": "Instruments, order books, liquidity, impact, execution",
    "T06": "No-arbitrage, options, Greeks, surfaces, hedging",
    "T07": "Curves, duration, short rates, credit risk",
    "T08": "Stationarity, ARIMA, GARCH, cointegration",
    "T09": "Factors, validation, features, ML, RMT",
    "T10": "Allocation, risk, costs, engines, diagnostics",
    "T11": "Perpetuals, AMMs, LVR, on-chain risk, MEV",
    "T12": "Data contracts, provenance, testing, publication",
    "T13": "Integrated research studies and clean-room reproduction",
}


def tracks() -> list[dict[str, Any]]:
    data = yaml.safe_load(GRAPH.read_text(encoding="utf-8"))
    return data["tracks"]


def root_table(items: list[dict[str, Any]]) -> str:
    rows = ["| Order | Learning destination | Purpose |", "|---:|---|---|"]
    for order, track in enumerate(items):
        track_id = track["id"]
        number = track_id[1:]
        title = track["title"]
        destination = f"[{number} — {title}](lectures/{track['path']}/)"
        rows.append(f"| {order} | {destination} | {ROOT_PURPOSES[track_id]} |")
    return "\n".join(rows)


def lecture_table(items: list[dict[str, Any]]) -> str:
    rows = ["| Track | Scope | Entry point |", "|---|---|---|"]
    for track in items:
        track_id = track["id"]
        number = track_id[1:]
        title = track["title"]
        rows.append(
            f"| {number}. {title} | {LECTURE_SCOPES[track_id]} | "
            f"[Track {number}]({track['path']}/README.md) |"
        )
    return "\n".join(rows)


def replace_block(text: str, table: str) -> str:
    start = text.index(START) + len(START)
    end = text.index(END, start)
    return text[:start] + "\n" + table + "\n" + text[end:]


def expected(path: Path, table: str) -> str:
    return replace_block(path.read_text(encoding="utf-8"), table)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("write", "check"), nargs="?", default="write")
    args = parser.parse_args()
    items = tracks()
    targets = {
        ROOT / "README.md": root_table(items),
        ROOT / "lectures" / "README.md": lecture_table(items),
    }
    stale = []
    for path, table in targets.items():
        generated = expected(path, table)
        if args.mode == "write":
            path.write_text(generated, encoding="utf-8")
        elif generated != path.read_text(encoding="utf-8"):
            stale.append(str(path.relative_to(ROOT)))
    if stale:
        print("curriculum index is stale: " + ", ".join(stale))
        return 1
    print(f"validated curriculum index for {len(items)} tracks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
