"""Check relative Markdown links without requiring a network connection."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)")


def check(path: Path) -> list[str]:
    errors: list[str] = []
    source = path.read_text(encoding="utf-8")
    for raw_target in LINK.findall(source):
        target = unquote(raw_target).strip("<>")
        parsed = urlparse(target)
        if parsed.scheme or parsed.netloc or target.startswith("#"):
            continue
        candidate = (path.parent / parsed.path).resolve()
        if not candidate.exists():
            errors.append(f"{path.relative_to(ROOT)} -> {target}")
    return errors


def main() -> int:
    failures = [error for path in sorted(ROOT.rglob("*.md")) for error in check(path)]
    if failures:
        print("Broken relative Markdown links:")
        print("\n".join(f"- {failure}" for failure in failures))
        return 1
    print(f"checked {len(tuple(ROOT.rglob('*.md')))} Markdown files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
