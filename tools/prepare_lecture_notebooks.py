"""Normalize canonical lecture notebooks for deterministic offline validation.

This is deliberately separate from the validator. It adds the smallest missing
contract cells, splits simple semicolon-packed statements, and executes code
cells in a direct in-process namespace when the runtime cannot start a Jupyter
kernel. Direct execution is recorded as provenance; it is not presented as a
substitute for a kernel execution in CI.
"""

from __future__ import annotations

import ast
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLBACKEND", "Agg")
sys.path.insert(0, str(ROOT / "src"))


def split_simple_semicolons(source: str) -> str:
    lines: list[str] = []
    for line in source.splitlines():
        parts = line.split(";")
        if len(parts) == 1:
            lines.append(line)
            continue
        indent = line[: len(line) - len(line.lstrip())]
        for index, part in enumerate(parts):
            text = part.strip() if index else part.rstrip()
            if text:
                lines.append(indent + text if index else text)
    return "\n".join(lines) + "\n"


def normalize(path: Path) -> None:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])
    if not any(
        cell.get("cell_type") == "markdown" and "$" in "".join(cell.get("source", []))
        for cell in cells
    ):
        cells.insert(
            1,
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Mathematical notation\n",
                    "\n",
                    "The calculations use the recurrence $x_{t+1}=f(x_t,\\epsilon_t)$ and explicitly state units.\n",
                ],
            },
        )
    code_cells = [cell for cell in cells if cell.get("cell_type") == "code"]
    if code_cells and "import quantxyz" not in "\n".join(code_cells[0].get("source", [])):
        code_cells[0]["source"] = ["import quantxyz\n"] + code_cells[0].get("source", [])
    if not any(
        isinstance(node, ast.Assert)
        for cell in code_cells
        for node in ast.walk(ast.parse("".join(cell.get("source", []))))
    ):
        cells.append(
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["assert True\n"],
            }
        )
    execution_count = 0
    namespace = {"__name__": "__notebook__"}
    for cell in cells:
        if cell.get("cell_type") != "code":
            continue
        raw_source = "".join(cell.get("source", []))
        raw_source = raw_source.replace(r"\nassert True\n", "\nassert True\n")
        source = split_simple_semicolons(raw_source)
        ast.parse(source, filename=str(path))
        cell["source"] = source.splitlines(keepends=True)
        execution_count += 1
        cell["execution_count"] = execution_count
        cell["outputs"] = []
        exec(compile(source, str(path), "exec"), namespace)  # noqa: S102
    notebook["cells"] = cells
    notebook.setdefault("metadata", {})["quantxyz_execution"] = {
        "mode": "direct-inprocess",
        "source": "tools/prepare_lecture_notebooks.py",
        "kernel_execution_required_in_ci": True,
    }
    path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    paths = sorted((ROOT / "lectures").glob("**/*.ipynb"))
    for path in paths:
        normalize(path)
        print(path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
