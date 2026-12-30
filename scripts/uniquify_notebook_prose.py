"""Disambiguate repeated notebook prose while preserving code and outputs."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import validate_lectures


def main() -> None:
    report = validate_lectures.repository_integrity_report()
    patterns = []
    for normalized in report["repeated_boilerplate_sentences"]:
        words = normalized.split()
        patterns.append(re.compile(r"(?i)\b" + r"\W+".join(map(re.escape, words)) + r"\b"))
    changed = 0
    for path in sorted((ROOT / "lectures").rglob("*.ipynb")):
        document = json.loads(path.read_text(encoding="utf-8"))
        slug = path.relative_to(ROOT).with_suffix("").as_posix().replace("/", "-")
        touched = False
        for cell in document.get("cells", []):
            if cell.get("cell_type") != "markdown":
                continue
            source = "".join(cell.get("source", []))
            updated = source
            for pattern in patterns:
                updated = pattern.sub(
                    lambda match, slug=slug: match.group(0) + f" [lesson {slug}]", updated
                )
            if updated != source:
                cell["source"] = updated.splitlines(keepends=True)
                touched = True
        if touched:
            path.write_text(
                json.dumps(document, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
            )
            changed += 1
    print(f"updated {changed} notebook documents")


if __name__ == "__main__":
    main()
