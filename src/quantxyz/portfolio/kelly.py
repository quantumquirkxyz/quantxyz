"""Fractional Kelly sizing with explicit leverage bounds."""

from __future__ import annotations


def fractional_kelly(
    edge: float, variance: float, fraction: float = 0.5, cap: float = 1.0
) -> float:
    """Return clipped f* = fraction * edge / variance."""
    if variance <= 0.0 or not 0.0 <= fraction <= 1.0 or cap <= 0.0:
        raise ValueError("variance, fraction, and cap have invalid values")
    raw = fraction * edge / variance
    return float(max(-cap, min(cap, raw)))
