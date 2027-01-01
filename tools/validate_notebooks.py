"""Validate and, optionally, execute repository notebooks.

The default mode is a strict structural audit. ``--execute`` performs a real
headless execution in memory and never writes results back to the repository.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
from pathlib import Path

try:
    from validate_lectures import (
        _ast_integrity_errors,
        _boilerplate_errors,
        _executed_cell_output_error,
        _math_errors,
        _unused_quantxyz_imports,
        inline_display_math_errors,
        repository_integrity_errors,
        stale_phase_path_errors,
    )
except ImportError:  # pragma: no cover - supports ``python -m tools.validate_notebooks``
    from tools.validate_lectures import (
        _ast_integrity_errors,
        _boilerplate_errors,
        _executed_cell_output_error,
        _math_errors,
        _unused_quantxyz_imports,
        inline_display_math_errors,
        repository_integrity_errors,
        stale_phase_path_errors,
    )

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_IMPORTS = {"requests", "urllib", "httpx", "yfinance", "ccxt"}
REQUIRED_MARKERS = ("objective", "limitations", "seed", "synthetic")


def notebook_paths() -> tuple[Path, ...]:
    paths = (
        set(ROOT.glob("lectures/**/*.ipynb"))
        | set(ROOT.glob("notebooks/**/*.ipynb"))
        | set(ROOT.glob("projects/**/*.ipynb"))
    )
    return tuple(sorted(p for p in paths if ".ipynb_checkpoints" not in p.parts))


def source(cell: dict[str, object]) -> str:
    value = cell.get("source", [])
    return "".join(value) if isinstance(value, list) else str(value)


def _has_latex(text: str) -> bool:
    return any(token in text for token in ("$$",)) or bool(re.search(r"(?<!\$)\$(?!\$)", text))


def validate_notebook(path: Path, *, require_executed: bool = True) -> list[str]:
    errors: list[str] = []
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read notebook JSON: {exc}"]
    if document.get("nbformat") != 4:
        errors.append("nbformat must be 4")
    cells = document.get("cells", [])
    if not isinstance(cells, list) or not cells:
        return errors + ["notebook must contain a non-empty cells list"]
    if cells[0].get("cell_type") != "markdown":
        errors.append("first cell must be markdown")
    text = "\n".join(source(cell) for cell in cells if isinstance(cell, dict))
    lowered = text.lower()
    for marker in REQUIRED_MARKERS:
        if marker not in lowered:
            errors.append(f"missing required marker: {marker}")
    markdown = "\n".join(source(cell) for cell in cells if cell.get("cell_type") == "markdown")
    errors.extend(_math_errors(markdown))
    errors.extend(inline_display_math_errors(markdown))
    errors.extend(_boilerplate_errors(markdown))
    errors.extend(stale_phase_path_errors(path, markdown))
    rebuilt_foundations = "01-mathematical-foundations" in path.parts and any(
        part[:2].isdigit() and part[1] == "." for part in path.parts
    )
    if rebuilt_foundations and not _has_latex(markdown):
        errors.append("notebook Markdown must contain delimited LaTeX math")
    code_cells = [cell for cell in cells if cell.get("cell_type") == "code"]
    if not code_cells:
        errors.append("notebook must contain code cells")
    execution_counts: list[int] = []
    for index, cell in enumerate(code_cells, start=1):
        cell_source = source(cell)
        try:
            tree = ast.parse(cell_source)
        except SyntaxError as exc:
            errors.append(f"code cell {index} is invalid Python: {exc}")
            continue
        for node in ast.walk(tree):
            names: set[str] = set()
            if isinstance(node, ast.Import):
                names = {alias.name.split(".")[0] for alias in node.names}
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = {node.module.split(".")[0]}
            forbidden = names & FORBIDDEN_IMPORTS
            if forbidden:
                errors.append(f"code cell {index} imports forbidden modules: {sorted(forbidden)}")
        if re.search(r";\s*\S", cell_source):
            errors.append(f"code cell {index} uses semicolon-packed statements")
        count = cell.get("execution_count")
        if require_executed and count is None:
            errors.append(f"code cell {index} has no execution_count; notebook is unexecuted")
        elif count is not None:
            if not isinstance(count, int) or isinstance(count, bool) or count < 1:
                errors.append(f"code cell {index} has invalid execution_count: {count!r}")
            else:
                execution_counts.append(count)
        outputs = cell.get("outputs", [])
        if not isinstance(outputs, list):
            errors.append(f"code cell {index} outputs must be a list")
        output_error = _executed_cell_output_error(cell)
        if output_error:
            errors.append(f"code cell {index}: {output_error}")
    if len(execution_counts) != len(set(execution_counts)):
        errors.append("executed code cells contain duplicate execution_count values")
    combined_code = "\n".join(source(cell) for cell in code_cells)
    errors.extend(_ast_integrity_errors(combined_code, path))
    if "quantxyz." not in text and "from quantxyz" not in text and "import quantxyz" not in text:
        errors.append("notebook must exercise quantxyz package APIs")
    for name in _unused_quantxyz_imports("\n".join(source(cell) for cell in code_cells)):
        errors.append(f"unused quantxyz import: {name}")
    has_embedded_visual = any(
        isinstance(output, dict)
        and isinstance(output.get("data"), dict)
        and any(key in output["data"] for key in ("image/png", "image/svg+xml"))
        for cell in code_cells
        for output in (cell.get("outputs", []) if isinstance(cell.get("outputs", []), list) else [])
    )
    if not has_embedded_visual:
        errors.append("notebook must contain a saved embedded PNG or SVG output")
    return errors


def execute_notebook(path: Path) -> str | None:
    """Run one notebook with nbclient, returning a diagnostic on failure."""
    try:
        import nbformat  # type: ignore[import-not-found]
        from nbclient import NotebookClient  # type: ignore[import-not-found]
    except ImportError as exc:
        return f"execution unavailable: missing notebook execution dependency ({exc})"
    try:
        document = nbformat.read(path, as_version=4)
        NotebookClient(document, timeout=120, kernel_name="python3", allow_errors=False).execute(
            cwd=str(ROOT)
        )
    except Exception as exc:  # noqa: BLE001  # backend errors vary by environment
        return f"headless execution failed: {type(exc).__name__}: {exc}"
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--execute", action="store_true", help="also execute every notebook headlessly"
    )
    parser.add_argument(
        "--allow-unexecuted",
        action="store_true",
        help="audit source without requiring saved execution counts",
    )
    parser.add_argument(
        "--execute-prefix",
        dest="execute_prefixes",
        action="append",
        default=[],
        help="restrict headless execution to notebooks under this relative path prefix",
    )
    args = parser.parse_args(argv)
    failures: dict[str, list[str]] = {}
    integrity_errors = repository_integrity_errors()
    if integrity_errors:
        failures["repository-integrity"] = integrity_errors
    paths = notebook_paths()
    for notebook in paths:
        errors = validate_notebook(notebook, require_executed=not args.allow_unexecuted)
        execute_this = args.execute and (
            not args.execute_prefixes
            or any(
                str(notebook.relative_to(ROOT)).startswith(prefix)
                for prefix in args.execute_prefixes
            )
        )
        if execute_this:
            runtime_error = execute_notebook(notebook)
            if runtime_error:
                errors.append(runtime_error)
        if errors:
            failures[str(notebook.relative_to(ROOT))] = errors
    if failures:
        for path, errors in failures.items():
            print(path + ":")
            for error in errors:
                print("  - " + error)
        return 1
    mode = " and headless execution" if args.execute else ""
    print(f"validated {len(paths)} notebooks{mode}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
