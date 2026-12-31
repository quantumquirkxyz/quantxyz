"""Validate canonical module artifact manifests and their referenced files."""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def validate() -> list[str]:
    graph = yaml.safe_load((ROOT / "lectures" / "learning-graph.yaml").read_text(encoding="utf-8"))
    errors: list[str] = []
    for track in graph["tracks"]:
        directory = ROOT / "lectures" / track["path"]
        manifest_path = directory / "artifact-manifest.yaml"
        if not manifest_path.is_file():
            errors.append(f"{track['id']}: missing artifact-manifest.yaml")
            continue
        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("module_id") != track["id"]:
            errors.append(f"{track['id']}: manifest module_id mismatch")
        for key in ("theory_note", "notebook"):
            value = manifest.get(key)
            if value and not (ROOT / value).is_file():
                errors.append(f"{track['id']}: missing {key} {value}")
        for item in manifest.get("worked_problems", []) + manifest.get("references", []):
            value = item.get("path")
            if value and not (ROOT / value).is_file():
                errors.append(f"{track['id']}: missing artifact {value}")
        gates = manifest.get("status_gates", {})
        if any(gates.values()):
            errors.append(f"{track['id']}: unverified gate cannot be true")
    return errors


if __name__ == "__main__":
    failures = validate()
    if failures:
        print("artifact-manifests:")
        print("\n".join(f"  - {failure}" for failure in failures))
        raise SystemExit(1)
    print("validated canonical artifact manifests")
