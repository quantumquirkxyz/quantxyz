"""Validate the learner-facing lecture-track contract."""

from __future__ import annotations

import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LECTURES = ROOT / "lectures"
REQUIRED_TRACKS = (
    "01-mathematical-foundations",
    "02-probability-statistics",
    "03-stochastic-computation",
    "04-markets-microstructure",
    "05-derivatives-asset-pricing",
    "06-econometrics-machine-learning",
    "07-risk-portfolios-execution-digital-assets",
    "08-research-engineering-publication",
)


def cell_source(cell: dict[str, object]) -> str:
    source = cell.get("source", [])
    return "".join(source) if isinstance(source, list) else str(source)


def validate_notebook(path: Path) -> list[str]:
    document = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if document.get("nbformat") != 4:
        errors.append("notebook must use nbformat 4")
    cells = document.get("cells", [])
    markdown = "\n".join(cell_source(cell) for cell in cells if cell.get("cell_type") == "markdown")
    code = [cell_source(cell) for cell in cells if cell.get("cell_type") == "code"]
    lowered = markdown.lower()
    for marker in ("objective", "limitations", "synthetic"):
        if marker not in lowered:
            errors.append(f"missing markdown marker: {marker}")
    if not code:
        errors.append("notebook must contain code cells")
    combined_code = "\n".join(code)
    if not any(token in combined_code for token in ("matplotlib", "plt.", "plot(", "hist(", "bar(")):
        errors.append("notebook must contain a visualization")
    if "assert " not in combined_code:
        errors.append("notebook must contain an assertion")
    for index, source in enumerate(code, start=1):
        try:
            ast.parse(source)
        except SyntaxError as exc:
            errors.append(f"code cell {index} has invalid Python: {exc}")
    return errors


def main() -> int:
    failures: dict[str, list[str]] = {}
    for track in REQUIRED_TRACKS:
        directory = LECTURES / track
        if not directory.is_dir():
            failures[track] = ["track directory is missing"]
            continue
        errors: list[str] = []
        if not (directory / "README.md").is_file():
            errors.append("README.md is missing")
        if not (directory / "references.md").is_file():
            errors.append("references.md is missing")
        theory = [path for path in directory.rglob("*.md") if path.name not in {"README.md", "references.md"}]
        notebooks = sorted(directory.rglob("*.ipynb"))
        if not theory:
            errors.append("no theory Markdown file found")
        if not notebooks:
            errors.append("no practical notebook found")
        for notebook in notebooks:
            errors.extend(f"{notebook.name}: {error}" for error in validate_notebook(notebook))
        if errors:
            failures[track] = errors
    if failures:
        for track, errors in failures.items():
            print(track + ":")
            for error in errors:
                print("  - " + error)
        return 1
    print(f"validated {len(REQUIRED_TRACKS)} conceptual lecture tracks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
