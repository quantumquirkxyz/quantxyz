"""Perform strict, source-level checks for repository LaTeX derivations."""

from __future__ import annotations

import re
from pathlib import Path

try:
    from validate_lectures import _boilerplate_errors, _math_errors, stale_phase_path_errors
except ImportError:  # pragma: no cover - supports ``python -m tools.validate_latex``
    from tools.validate_lectures import _boilerplate_errors, _math_errors, stale_phase_path_errors

ROOT = Path(__file__).resolve().parents[1]
LATEX_ROOT = ROOT / "papers" / "latex"
REQUIRED_DOMAINS = (
    "01-mathematical-foundations",
    "02-probability-statistics",
    "03-stochastic-computation",
    "04-markets-microstructure",
    "05-derivatives-asset-pricing",
    "06-econometrics-machine-learning",
    "07-risk-portfolios-execution-digital-assets",
    "08-research-engineering-publication",
)
INVALID_PATTERNS = (
    (re.compile(r"\\over\b"), r"use \\frac{...}{...} instead of \\over"),
    (re.compile(r"\\sqrt\s+(?!\{)"), r"use \\sqrt{...} with braces"),
    (
        re.compile(r"(?<!\\)\b(?:Delta_happrox|Delta|Gamma|Vega)=\b"),
        "use standard LaTeX Greek commands",
    ),
    (re.compile(r"\b(?:CBS|sigmaL|sigmaU|XT|ST)\b"), "write variables and symbols in LaTeX math"),
    (re.compile(r"\be\^\([^)]*\btimes\b[^)]*\)"), "write exponentiation in LaTeX math"),
)


def tex_files() -> tuple[Path, ...]:
    return tuple(sorted(LATEX_ROOT.rglob("*.tex")))


def validate(path: Path) -> list[str]:
    source = path.read_text(encoding="utf-8")
    errors: list[str] = _math_errors(source)
    errors.extend(_boilerplate_errors(source))
    errors.extend(stale_phase_path_errors(path, source))
    for marker in (r"\documentclass", r"\begin{document}", r"\end{document}"):
        if marker not in source:
            errors.append(f"missing {marker}")
    structural = re.sub(r"\\[{}]", "", source)
    if structural.count("{") != structural.count("}"):
        errors.append("unbalanced braces")
    for pattern, message in INVALID_PATTERNS:
        if pattern.search(source):
            errors.append(message)
    if "\\section*{References}" not in source and "\\bibliography{" not in source:
        errors.append("source must include a bibliography or References section")
    return errors


def main() -> int:
    failures: dict[str, list[str]] = {}
    if not LATEX_ROOT.is_dir():
        print("papers/latex directory is missing")
        return 1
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
