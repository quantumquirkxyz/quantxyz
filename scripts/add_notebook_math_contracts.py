"""Ensure recently deepened notebooks state their mathematical contract."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "01-ols.ipynb": "The estimator is $\\hat\\beta=(X^\\top X)^{-1}X^\\top y$ under full-rank design.",
    "01-ridge.ipynb": "The ridge solution is $\\hat\\beta_\\lambda=(X^\\top X+\\lambda I)^{-1}X^\\top y$ for $\\lambda>0$.",
    "01-purged.ipynb": "An event is $[t_0,t_1)$; a training event is removed when its interval intersects the test interval.",
}


def main() -> None:
    changed = 0
    for path in ROOT.glob("lectures/09-machine-learning-and-alpha-research/**/notebooks/*.ipynb"):
        if path.name not in TARGETS:
            continue
        document = json.loads(path.read_text(encoding="utf-8"))
        markdown = [
            cell for cell in document.get("cells", []) if cell.get("cell_type") == "markdown"
        ]
        text = "\n".join("".join(cell.get("source", [])) for cell in markdown)
        if "$" not in text:
            markdown[0]["source"] = [
                "".join(markdown[0].get("source", [])),
                "\n\n",
                TARGETS[path.name],
                "\n",
            ]
            path.write_text(
                json.dumps(document, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            changed += 1
    print(f"updated {changed} notebook math contracts")


if __name__ == "__main__":
    main()
