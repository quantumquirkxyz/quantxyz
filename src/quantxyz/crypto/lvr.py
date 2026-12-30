"""Impermanent-loss and loss-versus-rebalancing identities."""

from __future__ import annotations

from math import sqrt


def impermanent_loss(price_ratio: float) -> float:
    """Pool value relative to holding, minus one, for a 50/50 pool."""
    if price_ratio <= 0:
        raise ValueError("price_ratio must be positive")
    return 2 * sqrt(price_ratio) / (1 + price_ratio) - 1


def lvr_fraction(price_ratio: float) -> float:
    """Magnitude of divergence loss as a positive fraction."""
    return -impermanent_loss(price_ratio)
