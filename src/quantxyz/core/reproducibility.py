"""Small deterministic helpers for experiment lineage."""

from __future__ import annotations

import hashlib
import json
import platform
import sys
from typing import Any


def configuration_hash(configuration: dict[str, Any]) -> str:
    """Hash JSON-compatible configuration using canonical serialization."""
    payload = json.dumps(configuration, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def build_run_id(
    *,
    git_commit: str,
    configuration: dict[str, Any],
    data_manifest: str,
    seed: int,
) -> str:
    """Build a stable identifier from code, config, data lineage, and seed."""
    return configuration_hash(
        {
            "git_commit": git_commit,
            "configuration": configuration,
            "data_manifest": data_manifest,
            "seed": seed,
        }
    )[:16]


def environment_snapshot() -> dict[str, str]:
    """Return minimal environment metadata for an experiment manifest."""
    return {"python": sys.version.split()[0], "platform": platform.platform()}
