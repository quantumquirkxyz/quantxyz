"""Tests for the Phase 8 reproducibility command-line tools."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.build_release_manifest import (  # noqa: E402
    build_manifest,
    verify_manifest,
    write_manifest,
)


def test_manifest_is_deterministic(tmp_path: Path) -> None:
    first = build_manifest(ROOT, source_revision="test-revision")
    second = build_manifest(ROOT, source_revision="test-revision")
    assert first == second
    assert first["schema"] == "quantxyz.release-manifest.v1"
    assert first["file_count"] == len(first["files"])

    output = tmp_path / "manifest.json"
    write_manifest(first, output)
    assert verify_manifest(ROOT, output) == []


def test_manifest_cli_build_and_verify(tmp_path: Path) -> None:
    output = tmp_path / "manifest.json"
    build = subprocess.run(
        [
            sys.executable,
            "scripts/build_release_manifest.py",
            "build",
            "--output",
            str(output),
            "--source-revision",
            "cli-revision",
        ],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert build.returncode == 0, build.stderr

    payload = json.loads(output.read_text(encoding="utf-8"))
    assert payload["source_revision"] == "cli-revision"

    verify = subprocess.run(
        [
            sys.executable,
            "scripts/build_release_manifest.py",
            "verify",
            "--manifest",
            str(output),
        ],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    assert verify.returncode == 0, verify.stderr
