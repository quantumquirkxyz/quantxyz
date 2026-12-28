"""Numerical linear-algebra, simulation, and optimization utilities."""

from .linear_algebra import cholesky_factor, condition_number, qr_factor
from .monte_carlo import convergence_profile, monte_carlo_expectation, monte_carlo_pi
from .optimization import (
    quadratic_objective,
    solve_long_only_quadratic_program,
    validate_simplex_weights,
)

__all__ = [
    "cholesky_factor",
    "condition_number",
    "convergence_profile",
    "monte_carlo_expectation",
    "monte_carlo_pi",
    "qr_factor",
    "quadratic_objective",
    "solve_long_only_quadratic_program",
    "validate_simplex_weights",
]
