"""Generate conservative artifact manifests for canonical lecture tracks."""

from __future__ import annotations

import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "lectures" / "learning-graph.yaml"


def first_match(directory: Path, pattern: str) -> str | None:
    matches = sorted(directory.glob(pattern))
    return matches[0].relative_to(ROOT).as_posix() if matches else None


def build_manifest(track: dict[str, object]) -> dict[str, object]:
    directory = ROOT / "lectures" / str(track["path"])
    note = first_match(directory, "**/notes/*.md") or first_match(directory, "notes/*.md")
    notebook = first_match(directory, "**/notebooks/*.ipynb") or first_match(
        directory, "notebooks/*.ipynb"
    )
    problem = first_match(directory, "**/worked-problems/*.md") or first_match(
        directory, "worked-problems/*.md"
    )
    references = first_match(directory, "**/references.md") or first_match(
        directory, "references.md"
    )
    return {
        "module_id": track["id"],
        "title": track["title"],
        "status": "canonical",
        "depth": "foundational" if track["id"] in {"T00", "T01", "T02"} else "intermediate",
        "theory_note": note,
        "notebook": notebook,
        "worked_problems": ([{"id": f"{track['id']}.P01", "path": problem}] if problem else []),
        "references": ([{"path": references}] if references else []),
        "figures": [],
        "status_gates": {
            "mathematical": False,
            "numerical": False,
            "pedagogical": False,
            "software": False,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--graph", type=Path, default=GRAPH)
    args = parser.parse_args()
    graph = yaml.safe_load(args.graph.read_text(encoding="utf-8"))
    for track in graph["tracks"]:
        directory = ROOT / "lectures" / track["path"]
        directory.mkdir(parents=True, exist_ok=True)
        output = directory / "artifact-manifest.yaml"
        output.write_text(yaml.safe_dump(build_manifest(track), sort_keys=False), encoding="utf-8")
    print(f"generated {len(graph['tracks'])} canonical module manifests")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
