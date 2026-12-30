"""Content-addressed provenance primitives."""

from __future__ import annotations

import hashlib


def sha256_bytes(payload: bytes) -> str:
    """Return the lowercase SHA-256 digest for an immutable payload."""
    return hashlib.sha256(payload).hexdigest()
