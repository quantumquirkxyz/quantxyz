"""Perform strict, source-level checks for repository LaTeX derivations."""

from __future__ import annotations

import json
import re
from pathlib import Path

try:
    from validate_lectures import (
        _boilerplate_errors,
        _depth_error,
        _math_errors,
        repository_integrity_errors,
        stale_phase_path_errors,
    )
except ImportError:  # pragma: no cover - supports ``python -m tools.validate_latex``
    from tools.validate_lectures import (
        _boilerplate_errors,
        _depth_error,
        _math_errors,
        repository_integrity_errors,
        stale_phase_path_errors,
    )

ROOT = Path(__file__).resolve().parents[1]
LATEX_ROOT = ROOT / "papers" / "latex"
REQUIRED_DOMAINS = (
    "00-orientation-and-scientific-computing",
    "01-mathematical-foundations",
    "02-probability-statistics",
    "03-stochastic-calculus",
    "04-numerical-methods-and-simulation",
    "05-market-structure-and-microstructure",
    "06-derivatives-and-volatility",
    "07-fixed-income-rates-and-credit",
    "08-econometrics-and-time-series",
    "09-machine-learning-and-alpha-research",
    "10-portfolio-risk-and-backtesting",
    "11-digital-assets-and-defi-quant",
    "12-data-and-research-engineering",
    "13-end-to-end-capstone-studies",
)


def _unescaped_percent_errors(source: str) -> list[str]:
    r"""Reject literal percent signs inside Markdown math spans.

    A percent sign is safe in prose, but inside Markdown math it is a TeX
    comment marker.  Count backslashes immediately before the sign so ``\%``
    is accepted while a sign preceded by an even number of slashes is not.
    """
    errors: list[str] = []
    spans = re.compile(r"\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)", re.DOTALL)
    for match in spans.finditer(source):
        block = match.group(1) if match.group(1) is not None else match.group(2)
        if block is None:
            continue
        for offset, char in enumerate(block):
            if char != "%":
                continue
            slash_count = 0
            cursor = offset - 1
            while cursor >= 0 and block[cursor] == "\\":
                slash_count += 1
                cursor -= 1
            if slash_count % 2 == 0:
                errors.append("unescaped % inside Markdown math; use \\% or move % outside math")
                break
    return errors


INVALID_PATTERNS = (
    (
        re.compile(
            r"(?i)"
            + "Wave 5 "
            + "deepening: an auditable derivation"
            + r"|The quantity quantity represents|quantity = \\(7\\.0 - 2\\.0\\)"
        ),
        "generated historical boilerplate is forbidden",
    ),
    (
        re.compile(
            r"opSigma|(?<![A-Za-z])imes(?=[^A-Za-z]|$)|(?<![A-Za-z])heta(?=[^A-Za-z]|$)|(?<![A-Za-z])au(?=[^A-Za-z]|$)"
        ),
        "mangled LaTeX escape sequence",
    ),
    (re.compile(r"\\over\b"), r"use \\frac{...}{...} instead of \\over"),
    (re.compile(r"\\sqrt\s+(?!\{)"), r"use \\sqrt{...} with braces"),
    (
        re.compile(r"(?<!\\)\b(?:Delta_happrox|Delta|Gamma|Vega)=\b"),
        "use standard LaTeX Greek commands",
    ),
    (re.compile(r"\b(?:CBS|sigmaL|sigmaU|XT|ST)\b"), "write variables and symbols in LaTeX math"),
    (re.compile(r"\be\^\([^)]*\btimes\b[^)]*\)"), "write exponentiation in LaTeX math"),
    (
        re.compile(r"(?<!\$)\((?:W_t|\\(?:mu|sigma|Delta|Gamma|Theta|Vega))(?:[^)]*)\)"),
        "bare-parenthesis math must use $...$ delimiters",
    ),
    (
        re.compile(r"\\(?:hat|bar|tilde)\{[^}]+\}\{[^}]+\}"),
        "suspect missing subscript or superscript delimiter",
    ),
    (re.compile(r"\\(?:sum|prod|int)\{[^}]+\}"), "operator limits require _{...} or ^{...}"),
)


def _display_math_blank_line_errors(source: str) -> list[str]:
    errors: list[str] = []
    lines = source.splitlines()
    for index, line in enumerate(lines):
        if "$$" not in line:
            continue
        if line.strip() == "$$":
            if index > 0 and lines[index - 1].strip():
                errors.append("display $$ delimiter requires a blank line before it")
            if index + 1 < len(lines) and lines[index + 1].strip():
                errors.append("display $$ delimiter requires a blank line after it")
    return errors


def _inline_markdown_display_errors(source: str) -> list[str]:
    """Reject display delimiters sharing a line with prose or table content."""
    errors: list[str] = []
    for number, line in enumerate(source.splitlines(), start=1):
        if "$$" not in line:
            continue
        stripped = line.strip()
        if stripped == "$$" or (stripped.startswith("$$") and stripped.endswith("$$")):
            continue
        errors.append(f"inline $$ display math at line {number}")
    return errors


def _unspaced_math_differential_errors(source: str) -> list[str]:
    """Reject comma differentials without a thin-space TeX command."""
    errors: list[str] = []
    spans = re.compile(r"\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)", re.DOTALL)
    for match in spans.finditer(source):
        block = match.group(1) if match.group(1) is not None else match.group(2)
        if block is None:
            continue
        if re.search(r"(?<!\\),d[txsuyzw]\b", block):
            line = source.count("\n", 0, match.start()) + 1
            errors.append(rf"unspaced differential at line {line}; use \,d<variable>")
    return errors


def _strict_markdown_math_errors(source: str) -> list[str]:
    """Enforce the GitHub-safe Markdown math contract for every source file."""
    errors: list[str] = []
    lines = source.splitlines()
    for number, line in enumerate(lines, start=1):
        if "\\operatorname{" in line:
            errors.append(f"line {number}: use \\mathrm{{...}} instead of \\operatorname{{...}}")
        if "\\(" in line or "\\)" in line or "\\[" in line or "\\]" in line:
            errors.append(f"line {number}: use Markdown $...$ or $$...$$ delimiters")
        if re.search(r"`\$\$?|\$\$?`", line):
            errors.append(f"line {number}: do not wrap math delimiters in backticks")
    spans = re.compile(r"\$\$(.*?)\$\$|(?<!\$)\$(?!\$)(.*?)(?<!\$)\$(?!\$)", re.DOTALL)
    if len(re.findall(r"(?<!\\)\$\$", source)) % 2:
        errors.append("unbalanced $$ ... $$ math delimiters")
    single_source = re.sub(r"(?<!\\)\$\$", "", source)
    if len(re.findall(r"(?<!\\)\$(?!\$)", single_source)) % 2:
        errors.append("unbalanced $ ... $ math delimiters")
    for match in spans.finditer(source):
        block = match.group(1) if match.group(1) is not None else match.group(2)
        if block is None:
            continue
        if re.search(r"(?<!\\),d[txsuyzw]\b", block):
            line = source.count("\n", 0, match.start()) + 1
            errors.append(rf"line {line}: use \,d<variable> for differentials")
    display_open = True
    for index, line in enumerate(lines):
        if "$$" not in line:
            continue
        if line.strip() != "$$":
            errors.append(f"line {index + 1}: display $$ delimiters must occupy their own lines")
            continue
        if display_open:
            if index > 0 and lines[index - 1].strip():
                errors.append(f"line {index + 1}: opening $$ requires a blank line")
        elif index + 1 < len(lines) and lines[index + 1].strip():
            errors.append(f"line {index + 1}: closing $$ requires a blank line")
        display_open = not display_open
    return errors


def _markdown_and_notebook_math_errors() -> list[str]:
    errors: list[str] = []
    candidates = list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.ipynb"))
    for path in candidates:
        source = path.read_text(encoding="utf-8")
        if path.suffix == ".ipynb":
            try:
                document = json.loads(source)
                source = "\n".join(
                    "".join(cell.get("source", []))
                    for cell in document.get("cells", [])
                    if cell.get("cell_type") == "markdown"
                )
            except json.JSONDecodeError:
                continue
        errors.extend(
            f"{path.relative_to(ROOT)}: {message}"
            for message in _inline_markdown_display_errors(source)
        )
        errors.extend(
            f"{path.relative_to(ROOT)}: {message}"
            for message in _unspaced_math_differential_errors(source)
        )
        errors.extend(
            f"{path.relative_to(ROOT)}: {message}"
            for message in _strict_markdown_math_errors(source)
        )
    return errors


def tex_files() -> tuple[Path, ...]:
    return tuple(sorted(LATEX_ROOT.rglob("*.tex")))


def validate(path: Path) -> list[str]:
    source = path.read_text(encoding="utf-8")
    # TeX sources legitimately use equation/align environments and ordinary
    # parentheses inside math mode. Those are rejected by the Markdown-facing
    # delimiter checker, so only retain delimiter balance and content errors
    # that apply to standalone TeX source here.
    errors: list[str] = [
        error
        for error in _math_errors(source)
        if not error.startswith("unsupported math delimiter")
        and not error.startswith("bare-parenthesis math")
        and not error.startswith("non-GitHub math delimiters")
    ]
    errors.extend(_boilerplate_errors(source))
    errors.extend(stale_phase_path_errors(path, source))
    depth_error = _depth_error(path, "latex")
    if depth_error:
        errors.append(depth_error)
    errors.extend(_display_math_blank_line_errors(source))
    for marker in (r"\documentclass", r"\begin{document}", r"\end{document}"):
        if marker not in source:
            errors.append(f"missing {marker}")
    structural = re.sub(r"\\[{}]", "", source)
    if structural.count("{") != structural.count("}"):
        errors.append("unbalanced braces")
    for pattern, message in INVALID_PATTERNS:
        if message.startswith("bare-parenthesis math"):
            continue
        if pattern.search(source):
            errors.append(message)
    if "\\section*{References}" not in source and "\\bibliography{" not in source:
        errors.append("source must include a bibliography or References section")
    return errors


def main() -> int:
    failures: dict[str, list[str]] = {}
    integrity_errors = repository_integrity_errors()
    if integrity_errors:
        failures["repository-integrity"] = integrity_errors
    if not LATEX_ROOT.is_dir():
        print("papers/latex directory is missing")
        return 1
    markdown_math_errors = _markdown_and_notebook_math_errors()
    if markdown_math_errors:
        failures["markdown-math"] = markdown_math_errors
    for domain in REQUIRED_DOMAINS:
        directory = LATEX_ROOT / domain
        sources = sorted(directory.glob("*.tex")) if directory.is_dir() else []
        if not sources:
            failures[domain] = ["no LaTeX source found for conceptual domain"]
            continue
        for path in sources:
            errors = validate(path)
            if errors:
                failures[str(path.relative_to(ROOT))] = errors
    readme = LATEX_ROOT / "README.md"
    if readme.is_file() and any(
        line.strip() != "| --- | --- | --- |" and "--" in line
        for line in readme.read_text(encoding="utf-8").splitlines()
    ):
        failures[str(readme.relative_to(ROOT))] = [
            "use Markdown em dashes or spaced hyphens instead of raw --"
        ]
    for markdown_path in sorted((ROOT / "lectures").rglob("*.md")):
        errors = _unescaped_percent_errors(markdown_path.read_text(encoding="utf-8"))
        if errors:
            failures[str(markdown_path.relative_to(ROOT))] = errors
    if failures:
        for path, errors in failures.items():
            print(path + ":")
            for error in errors:
                print("  - " + error)
        return 1
    print(f"validated {len(tex_files())} LaTeX sources")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
