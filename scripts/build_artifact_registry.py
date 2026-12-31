"""Build a deterministic registry for repository artifacts.

The registry makes the distinction between canonical learning content and
historical or auxiliary material explicit. It is generated from paths, while
verification gates remain conservative until a module earns them.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SEARCH_ROOTS = ("docs", "governance", "lectures", "notebooks", "papers", "projects", "research")
EXTENSIONS = {".md", ".tex", ".ipynb", ".yaml", ".yml"}


def classify(path: Path) -> tuple[str, str]:
    text = path.as_posix()
    if "/archive/" in f"/{text}/" or text.startswith(("docs/archive/", "research/archive/")):
        return "historical", "archive"
    if text.startswith("lectures/"):
        return "canonical", "textbook_chapter" if path.suffix == ".md" else "auxiliary"
    if text.startswith("research/"):
        return "canonical", "research_log"
    if text.startswith("projects/"):
        return "canonical", "protocol"
    if text.startswith("papers/"):
        return "canonical", "textbook_chapter"
    return "auxiliary", "reference_map"


def build() -> dict[str, object]:
    artifacts = []
    for root_name in SEARCH_ROOTS:
        for path in sorted((ROOT / root_name).rglob("*")):
            if not path.is_file() or path.suffix not in EXTENSIONS:
                continue
            status, role = classify(path.relative_to(ROOT))
            artifacts.append(
                {
                    "path": path.relative_to(ROOT).as_posix(),
                    "status": status,
                    "depth": "foundational"
                    if path.parts[1:2] == ("00-orientation-and-scientific-computing",)
                    else "intermediate",
                    "role": role,
                    "verified": {
                        "mathematical": False,
                        "numerical": False,
                        "pedagogical": False,
                        "software": False,
                    },
                }
            )
    return {"version": "1.0", "generated": True, "artifacts": artifacts}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path, default=ROOT / "governance" / "artifact-registry.yaml"
    )
    args = parser.parse_args()
    args.output.write_text(yaml.safe_dump(build(), sort_keys=False), encoding="utf-8")
    print(f"registered artifacts in {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
