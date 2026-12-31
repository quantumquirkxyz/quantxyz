"""Validate the canonical lecture DAG and its learner-facing indexes."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
GRAPH = ROOT / "lectures" / "learning-graph.yaml"


def load_graph(path: Path = GRAPH) -> dict[str, Any]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("tracks"), list):
        raise TypeError("learning graph must contain a tracks list")
    return data


def validate_graph(data: dict[str, Any]) -> list[str]:
    tracks = data["tracks"]
    ids = [track.get("id") for track in tracks]
    errors: list[str] = []
    if len(ids) != len(set(ids)):
        errors.append("duplicate track id")
    known = set(ids)
    edges: dict[str, list[str]] = {}
    for track in tracks:
        track_id = track.get("id")
        path = track.get("path")
        if not isinstance(track_id, str) or not isinstance(path, str):
            errors.append("every track needs string id and path")
            continue
        if not (ROOT / "lectures" / path).is_dir():
            errors.append(f"missing lecture directory: {path}")
        prerequisites = track.get("prerequisites", [])
        if not isinstance(prerequisites, list):
            errors.append(f"{track_id}: prerequisites must be a list")
            prerequisites = []
        unknown = sorted(set(prerequisites) - known)
        errors.extend(f"{track_id}: unknown prerequisite {item}" for item in unknown)
        edges[track_id] = prerequisites

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            errors.append(f"prerequisite cycle at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for prerequisite in edges.get(node, []):
            if prerequisite in edges:
                visit(prerequisite)
        visiting.remove(node)
        visited.add(node)

    for track_id in edges:
        visit(track_id)
    return sorted(set(errors))


def validate_readme_order(data: dict[str, Any]) -> list[str]:
    expected = [track["path"] for track in data["tracks"]]
    root_text = (ROOT / "README.md").read_text(encoding="utf-8")
    lecture_text = (ROOT / "lectures" / "README.md").read_text(encoding="utf-8")
    errors: list[str] = []
    for name, text in (("README.md", root_text), ("lectures/README.md", lecture_text)):
        positions = [
            text.find(f"lectures/{path}") if name == "README.md" else text.find(path)
            for path in expected
        ]
        missing = [path for path, position in zip(expected, positions) if position < 0]
        if missing:
            errors.append(f"{name}: missing track links {missing}")
        present = [position for position in positions if position >= 0]
        if present != sorted(present):
            errors.append(f"{name}: track links are not in canonical order")
    return errors


def validate() -> list[str]:
    data = load_graph()
    return validate_graph(data) + validate_readme_order(data)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true")
    parser.parse_args()
    errors = validate()
    if errors:
        print("curriculum-index:")
        print("\n".join(f"  - {error}" for error in errors))
        return 1
    print(f"validated curriculum DAG with {len(load_graph()['tracks'])} tracks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
