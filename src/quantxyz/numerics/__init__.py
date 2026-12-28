"""Numerical linear-algebra and simulation utilities."""

from .linear_algebra import cholesky_factor, condition_number, qr_factor

__all__ = ["cholesky_factor", "condition_number", "qr_factor"]
