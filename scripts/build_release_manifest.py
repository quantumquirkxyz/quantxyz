"""Build or verify a deterministic source-artifact manifest.

The manifest deliberately excludes itself.  This prevents a recursive hash and
makes the file useful as a release descriptor that can be regenerated from a
clean checkout.  It records only tracked text/binary files and their SHA-256
digests; it does not copy data or credentials.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "quantxyz.release-manifest.v1"
DEFAULT_OUTPUT = Path("release-manifest.json")
SELF_PATH = DEFAULT_OUTPUT.as_posix()


def _run_git(root: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def _tracked_files(root: Path) -> list[str]:
    output = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        check=True,
        capture_output=True,
    ).stdout
    paths = [item.decode("utf-8") for item in output.split(b"\0") if item]
    return sorted(path for path in paths if path != SELF_PATH and (root / path).is_file())


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_manifest(root: Path, source_revision: str | None = None) -> dict[str, Any]:
    """Return a canonical manifest for the tracked files in ``root``."""
    revision = source_revision or _run_git(root, "rev-parse", "HEAD")
    files = []
    for relative in _tracked_files(root):
        path = root / relative
        files.append({"path": relative, "sha256": _sha256(path), "size_bytes": path.stat().st_size})
    return {
        "schema": SCHEMA_VERSION,
        "source_revision": revision,
        "file_count": len(files),
        "files": files,
    }


def write_manifest(manifest: dict[str, Any], output: Path) -> None:
    output.write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def verify_manifest(root: Path, manifest_path: Path, check_revision: bool = False) -> list[str]:
    """Return verification errors; an empty list means the manifest matches."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors: list[str] = []
    if manifest.get("schema") != SCHEMA_VERSION:
        errors.append("unsupported manifest schema")
    expected_files = manifest.get("files", [])
    if manifest.get("file_count") != len(expected_files):
        errors.append("file_count does not match files")
    if check_revision:
        current = _run_git(root, "rev-parse", "HEAD")
        candidates = {current}
        parent_result = subprocess.run(
            ["git", "rev-parse", "HEAD^"],
            cwd=root,
            check=False,
            capture_output=True,
            text=True,
        )
        if parent_result.returncode == 0:
            candidates.add(parent_result.stdout.strip())
        if manifest.get("source_revision") not in candidates:
            errors.append("source_revision does not match HEAD or the manifest commit parent")

    expected_paths = {entry.get("path") for entry in expected_files}
    for entry in expected_files:
        relative = entry.get("path")
        if not isinstance(relative, str):
            errors.append("manifest contains a non-string path")
            continue
        path = root / relative
        if not path.is_file():
            errors.append(f"missing file: {relative}")
            continue
        if _sha256(path) != entry.get("sha256"):
            errors.append(f"digest mismatch: {relative}")
        if path.stat().st_size != entry.get("size_bytes"):
            errors.append(f"size mismatch: {relative}")

    actual_paths = set(_tracked_files(root))
    unexpected = sorted(actual_paths - expected_paths)
    errors.extend(f"unlisted tracked file: {relative}" for relative in unexpected)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    build = subparsers.add_parser("build", help="write a deterministic manifest")
    build.add_argument("--root", type=Path, default=Path("."))
    build.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    build.add_argument("--source-revision")
    verify = subparsers.add_parser("verify", help="verify files against a manifest")
    verify.add_argument("--root", type=Path, default=Path("."))
    verify.add_argument("--manifest", type=Path, default=DEFAULT_OUTPUT)
    verify.add_argument("--check-revision", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.command == "build":
        output = args.output if args.output.is_absolute() else root / args.output
        write_manifest(build_manifest(root, args.source_revision), output)
        print(output)
        return 0
    errors = verify_manifest(
        root,
        args.manifest if args.manifest.is_absolute() else root / args.manifest,
        args.check_revision,
    )
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("manifest verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
