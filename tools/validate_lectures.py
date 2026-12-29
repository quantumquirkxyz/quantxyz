"""Validate the conceptual lecture-track contract.

This validator is deliberately source-only. It checks that theory notes and
notebooks declare the artifacts promised by ``lectures/README.md``; it does
not claim that a notebook ran successfully. Use ``tools/validate_notebooks.py
--execute`` for an actual headless execution attempt.
"""

from __future__ import annotations

import ast
import json
import re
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
MATH_DELIMITER_RE = re.compile(r"\$\$|(?<!\$)\$(?!\$)|\\\(|\\\[")
FORBIDDEN_MATH_PATTERNS = (
    (re.compile(r"\\over\b"), "use \\frac{...}{...} instead of \\over"),
    (re.compile(r"\\sqrt\s+(?!\{)"), "use \\sqrt{...} with braces"),
    (re.compile(r"\bDelta_happrox\b"), "write \\Delta_h\\approx in math mode"),
    (re.compile(r"(?<!\\)\b(?:Delta|Gamma|Vega)="), "write the Greek with a LaTeX command"),
    (re.compile(r"\b(?:CBS|sigmaL|sigmaU)\("), "write the symbol using LaTeX math"),
    (re.compile(r"\be\^\([^)]*\btimes\b[^)]*\)"), "write exponentiation in LaTeX math"),
    (re.compile(r"\b(?:XT|ST)\b"), "write terminal variables as $X_T$ or $S_T$"),
    (re.compile(r"(?<!\\)\bmax\("), "write \\max in LaTeX math"),
    (re.compile(r"(?<!\\)\bln\("), "write \\ln in LaTeX math"),
)


def cell_source(cell: dict[str, object]) -> str:
    value = cell.get("source", [])
    return "".join(value) if isinstance(value, list) else str(value)


def _math_errors(text: str) -> list[str]:
    return [message for pattern, message in FORBIDDEN_MATH_PATTERNS if pattern.search(text)]


def validate_theory(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors = _math_errors(text)
    if not MATH_DELIMITER_RE.search(text):
        errors.append("theory note must contain delimited LaTeX math")
    lowered = text.lower()
    if "assumption" not in lowered and "assume" not in lowered:
        errors.append("theory note must state assumptions")
    if "05-derivatives-asset-pricing" in path.parts:
        required_values = ("0.636831", "0.559618", "10.450584", "5.573526")
        missing = [value for value in required_values if value not in text]
        if missing:
            errors.append(
                "Black–Scholes example is incomplete; missing values: " + ", ".join(missing)
            )
        if "parity" not in lowered or "5.573526" not in text:
            errors.append("worked example must numerically verify put-call parity")
        if re.search(
            r"evaluate\s+N\([^\n]+\).*substitute\s*\.?$", text, re.IGNORECASE | re.MULTILINE
        ):
            errors.append(
                "worked example stops at evaluation instructions instead of final numbers"
            )
    return errors


def validate_notebook(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read notebook JSON: {exc}"]
    if document.get("nbformat") != 4:
        errors.append("notebook must use nbformat 4")
    cells = document.get("cells", [])
    if not isinstance(cells, list):
        return errors + ["cells must be a list"]
    markdown = "\n".join(
        cell_source(cell)
        for cell in cells
        if isinstance(cell, dict) and cell.get("cell_type") == "markdown"
    )
    code_cells = [
        cell for cell in cells if isinstance(cell, dict) and cell.get("cell_type") == "code"
    ]
    lowered = markdown.lower()
    for marker in ("objective", "limitations", "synthetic"):
        if marker not in lowered:
            errors.append(f"missing markdown marker: {marker}")
    if not code_cells:
        errors.append("notebook must contain code cells")
    if not MATH_DELIMITER_RE.search(markdown):
        errors.append("notebook Markdown must contain delimited LaTeX math")
    combined_code = "\n".join(cell_source(cell) for cell in code_cells)
    if not any(
        token in combined_code for token in ("matplotlib", "plt.", "plot(", "hist(", "bar(")
    ):
        errors.append("notebook must contain a visualization")
    if not re.search(r"\bassert\b", combined_code):
        errors.append("notebook must contain an assertion")
    for index, cell in enumerate(code_cells, start=1):
        source = cell_source(cell)
        try:
            ast.parse(source)
        except SyntaxError as exc:
            errors.append(f"code cell {index} has invalid Python: {exc}")
        if re.search(r";\s*\S", source):
            errors.append(f"code cell {index} uses semicolon-packed statements")
    if path.is_relative_to(LECTURES) and not re.search(
        r"(?:from|import)\s+quantxyz(?:\.|\s|$)", combined_code
    ):
        errors.append("canonical lecture notebook must import implementation code from quantxyz")
    if path.name.startswith("derivatives") and re.search(
        r"^def\s+(?:N|bs)\s*\(", combined_code, re.MULTILINE
    ):
        errors.append("derivatives notebook re-implements pricing functions inline")
    return errors


def main() -> int:
    failures: dict[str, list[str]] = {}
    for track in REQUIRED_TRACKS:
        directory = LECTURES / track
        if not directory.is_dir():
            failures[track] = ["track directory is missing"]
            continue
        errors: list[str] = []
        for required in ("README.md", "references.md"):
            if not (directory / required).is_file():
                errors.append(f"{required} is missing")
        theory = [
            p for p in directory.rglob("*.md") if p.name not in {"README.md", "references.md"}
        ]
        notebooks = sorted(directory.rglob("*.ipynb"))
        if not theory:
            errors.append("no theory Markdown file found")
        if not notebooks:
            errors.append("no practical notebook found")
        for note in theory:
            errors.extend(
                f"{note.relative_to(directory)}: {error}" for error in validate_theory(note)
            )
        for notebook in notebooks:
            errors.extend(
                f"{notebook.relative_to(directory)}: {error}"
                for error in validate_notebook(notebook)
            )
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
