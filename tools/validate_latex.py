"""Perform source-level checks for repository LaTeX derivations."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEX_FILES = tuple(sorted((ROOT / "papers" / "latex").glob("phase-*/*.tex")))


def validate(path: Path) -> list[str]:
    source = path.read_text(encoding="utf-8")
    errors: list[str] = []
    for marker in ("\\documentclass", "\\begin{document}", "\\end{document}"):
        if marker not in source:
            errors.append(f"missing {marker}")
    if source.count("{") != source.count("}"):
        errors.append("unbalanced braces")
    return errors


def main() -> int:
    failures = {}
    for path in TEX_FILES:
        errors = validate(path)
        if errors:
            failures[str(path.relative_to(ROOT))] = errors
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
