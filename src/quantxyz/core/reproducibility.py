"""Small reproducibility helpers for research runs."""

from __future__ import annotations

import hashlib
import json
import random
from typing import Any

import numpy as np


def seed_everything(seed: int) -> np.random.Generator:
    """Seed Python and NumPy and return a dedicated NumPy generator."""
    if seed < 0:
        raise ValueError("seed must be non-negative")
    random.seed(seed)
    np.random.seed(seed)
    return np.random.default_rng(seed)


def configuration_hash(configuration: dict[str, Any]) -> str:
    """Return a stable SHA-256 hash for a JSON-compatible configuration."""
    payload = json.dumps(configuration, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()
