"""Write the deterministic Phase 1 synthetic study artifact."""

from __future__ import annotations

import json
from pathlib import Path

from quantxyz.experiments import run_phase01


def main() -> None:
    output = Path(__file__).with_name("results") / "phase01-study.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(run_phase01(), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
