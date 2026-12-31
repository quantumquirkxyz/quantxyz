"""Generate a conservative curriculum completeness matrix from the graph."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def level(value: bool) -> str:
    return "Verified" if value else "Partial"


def main() -> int:
    graph = yaml.safe_load((ROOT / "lectures" / "learning-graph.yaml").read_text())
    rows = [
        "# Curriculum Completeness Matrix",
        "",
        "> Generated from `lectures/learning-graph.yaml`. A module is not marked Verified merely because files exist.",
        "",
        "| Module | Status | Defs | Theorems | Proofs | Problems | Notebook | Code/Tests | Figures | Refs | Mastery |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for track in graph["tracks"]:
        path = ROOT / "lectures" / track["path"]
        has_note = any(path.rglob("notes/*.md"))
        has_notebook = any(path.rglob("*.ipynb"))
        has_problem = any(path.rglob("worked-problems/*.md"))
        has_refs = (path / "references.md").exists() or any(path.rglob("references.md"))
        status = "Partial" if all((has_note, has_notebook, has_problem)) else "Weak"
        rows.append(
            f"| {track['id']} {track['title']} | {status} | {level(has_note)} | Weak | Weak | {level(has_problem)} | {level(has_notebook)} | Partial | Partial | {level(has_refs)} | Partial |"
        )
    output = ROOT / "docs" / "curriculum-matrix.md"
    output.write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"generated {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
