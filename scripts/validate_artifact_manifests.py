"""Validate canonical module artifact manifests and their referenced files."""

from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MODULE_ID = re.compile(r"^T\d{2}\.\d{2}$")
PROBLEM_ID = re.compile(r"^T\d{2}\.\d{2}\.P\d{2}$")


def _existing_path(value: object) -> bool:
    return isinstance(value, str) and (ROOT / value).exists()


def _validate_module(track_id: str, item: dict[str, object], errors: list[str]) -> None:
    module_id = item.get("id")
    prefix = f"{track_id}:{module_id}"
    if (
        not isinstance(module_id, str)
        or not MODULE_ID.fullmatch(module_id)
        or not module_id.startswith(f"{track_id}.")
    ):
        errors.append(f"{prefix}: invalid canonical module id")
    if not isinstance(item.get("path"), str) or not (ROOT / str(item["path"])).is_dir():
        errors.append(f"{prefix}: missing module path")

    for key in ("theory_note", "notebook"):
        value = item.get(key)
        if value is not None and not isinstance(value, str):
            errors.append(f"{prefix}: {key} must be a path or null")
        elif isinstance(value, str) and not _existing_path(value):
            errors.append(f"{prefix}: missing {key} {value}")

    for key in ("implementation", "tests"):
        values = item.get(key)
        if not isinstance(values, list) or not values:
            errors.append(f"{prefix}: {key} must be a non-empty path list")
            continue
        for value in values:
            if not isinstance(value, str) or not _existing_path(value):
                errors.append(f"{prefix}: missing {key} artifact {value}")

    tolerance = item.get("tolerance")
    if not isinstance(tolerance, dict):
        errors.append(f"{prefix}: tolerance must be a mapping")
    else:
        for key in ("absolute", "relative"):
            value = tolerance.get(key)
            if not isinstance(value, (int, float)) or value <= 0:
                errors.append(f"{prefix}: tolerance.{key} must be positive")
        if not isinstance(tolerance.get("status"), str) or not tolerance["status"]:
            errors.append(f"{prefix}: tolerance.status must explain verification state")

    gates = item.get("status_gates")
    if not isinstance(gates, dict) or set(gates) != {
        "mathematical",
        "numerical",
        "pedagogical",
        "software",
    }:
        errors.append(f"{prefix}: status_gates must contain the four canonical gates")
    elif any(not isinstance(value, bool) for value in gates.values()):
        errors.append(f"{prefix}: status_gates values must be boolean")
    elif any(gates.values()):
        errors.append(f"{prefix}: unverified gate cannot be true")

    problems = item.get("worked_problems", [])
    if not isinstance(problems, list):
        errors.append(f"{prefix}: worked_problems must be a list")
    else:
        for problem in problems:
            if not isinstance(problem, dict) or not PROBLEM_ID.fullmatch(
                str(problem.get("id", ""))
            ):
                errors.append(f"{prefix}: invalid worked problem id {problem}")
            elif not str(problem["id"]).startswith(f"{module_id}."):
                errors.append(f"{prefix}: worked problem id is not module-scoped")
            if not isinstance(problem, dict) or not _existing_path(problem.get("path")):
                errors.append(f"{prefix}: missing worked problem {problem}")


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
        if manifest.get("schema_version") != "2.0":
            errors.append(f"{track['id']}: unsupported semantic manifest schema")
        modules = manifest.get("modules")
        if not isinstance(modules, list) or not modules:
            errors.append(f"{track['id']}: modules must be a non-empty list")
            modules = []
        seen: set[str] = set()
        for item in modules:
            if isinstance(item, dict):
                _validate_module(track["id"], item, errors)
                module_id = item.get("id")
                if isinstance(module_id, str):
                    if module_id in seen:
                        errors.append(f"{track['id']}: duplicate module id {module_id}")
                    seen.add(module_id)
            else:
                errors.append(f"{track['id']}: module entry must be a mapping")
        for key in ("theory_note", "notebook"):
            value = manifest.get(key)
            if value and not (ROOT / value).is_file():
                errors.append(f"{track['id']}: missing {key} {value}")
        for item in manifest.get("worked_problems", []) + manifest.get("references", []):
            value = item.get("path")
            if value and not (ROOT / value).is_file():
                errors.append(f"{track['id']}: missing artifact {value}")
        figures = manifest.get("figures", [])
        if not isinstance(figures, list):
            errors.append(f"{track['id']}: figures must be a list")
        else:
            for figure in figures:
                if not isinstance(figure, dict):
                    errors.append(f"{track['id']}: figure entry must be a mapping")
                    continue
                value = figure.get("path")
                if not isinstance(value, str) or not (ROOT / value).is_file():
                    errors.append(f"{track['id']}: missing figure {value}")
                if not isinstance(figure.get("generated_by"), str) or not figure["generated_by"]:
                    errors.append(f"{track['id']}: figure generated_by must be declared")
        gates = manifest.get("status_gates", {})
        if set(gates) != {"mathematical", "numerical", "pedagogical", "software"}:
            errors.append(
                f"{track['id']}: track status_gates must contain the four canonical gates"
            )
        elif any(not isinstance(value, bool) for value in gates.values()):
            errors.append(f"{track['id']}: track status_gates values must be boolean")
        elif any(gates.values()):
            errors.append(f"{track['id']}: unverified gate cannot be true")
    return errors


if __name__ == "__main__":
    failures = validate()
    if failures:
        print("artifact-manifests:")
        print("\n".join(f"  - {failure}" for failure in failures))
        raise SystemExit(1)
    print("validated canonical artifact manifests")
