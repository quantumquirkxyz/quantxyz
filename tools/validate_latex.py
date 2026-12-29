"""Perform source-level checks for the repository LaTeX derivations.

A full PDF build depends on an installed TeX distribution. This validator does
not replace compilation; it catches malformed source before a TeX build.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEX_FILES = tuple(sorted((ROOT / "papers" / "latex").glob("phase-*/*.tex")))


def validate(path: Path) -> list[str]:
    source = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if "\\documentclass" not in source:
        errors.append("missing documentclass")
    if "\\begin{document}" not in source:
        errors.append("missing document start")
    if "\\end{document}" not in source:
        errors.append("missing document end")
    depth = 0
    escaped = False
    for char in source:
        if char == "{" and not escaped:
            depth += 1
        elif char == "}" and not escaped:
            depth -= 1
            if depth < 0:
                errors.append("unbalanced closing brace")
                break
        escaped = char == "\\" and not escaped
        if char != "\":
            escaped = False
    if depth != 0:
        errors.append("unbalanced braces")
    return errors


def main() -> int:
    failures = {str(path.relative_to(ROOT)): errors for path in TEX_FILES if (errors := validate(path))}
    if failures:
        for path, errors in failures.items():
            print(path + ":")
            for error in errors:
                print("  - " + error)
        return 1
    print(f"validated {len(TEX_FILES)} LaTeX sources")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
