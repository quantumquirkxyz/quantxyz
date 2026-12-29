"""Validate deterministic offline notebook conventions using only the standard library."""
from __future__ import annotations
import ast
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = (
    ROOT / "notebooks" / "phase-01" / "01-numerical-foundations.ipynb",
    ROOT / "notebooks" / "phase-02" / "01-stochastic-computation.ipynb",
)
REQUIRED_MARKERS = ("objective", "limitations", "seed", "synthetic")
FORBIDDEN_IMPORTS = {"requests", "urllib", "httpx", "yfinance", "ccxt"}

def source(cell: dict[str, object]) -> str:
    value = cell.get("source", [])
    return "".join(value) if isinstance(value, list) else str(value)

def validate_notebook(path: Path) -> list[str]:
    document = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if document.get("nbformat") != 4:
        errors.append("nbformat must be 4")
    cells = document.get("cells", [])
    if not cells or cells[0].get("cell_type") != "markdown":
        errors.append("first cell must be markdown")
    text = "\n".join(source(cell) for cell in cells)
    for marker in REQUIRED_MARKERS:
        if marker not in text.lower():
            errors.append(f"missing required marker: {marker}")
    code_cells = [cell for cell in cells if cell.get("cell_type") == "code"]
    if not code_cells:
        errors.append("notebook must contain code cells")
    for index, cell in enumerate(code_cells, start=1):
        try:
            tree = ast.parse(source(cell))
        except SyntaxError as exc:
            errors.append(f"code cell {index} is invalid Python: {exc}")
            continue
        for node in ast.walk(tree):
            names = set()
            if isinstance(node, ast.Import):
                names = {alias.name.split(".")[0] for alias in node.names}
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = {node.module.split(".")[0]}
            forbidden = names & FORBIDDEN_IMPORTS
            if forbidden:
                errors.append(f"code cell {index} imports forbidden modules: {sorted(forbidden)}")
    if "quantxyz." not in text:
        errors.append("notebook must exercise quantxyz package APIs")
    return errors

def main() -> int:
    failures = {}
    for notebook in NOTEBOOKS:
        errors = validate_notebook(notebook)
        if errors:
            failures[str(notebook.relative_to(ROOT))] = errors
    if failures:
        for path, errors in failures.items():
            print(path + ":")
            for error in errors:
                print("  - " + error)
        return 1
    print(f"validated {len(NOTEBOOKS)} deterministic offline notebooks")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
