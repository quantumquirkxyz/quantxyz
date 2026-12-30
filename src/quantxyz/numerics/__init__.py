"""Numerical linear-algebra, simulation, and optimization utilities."""

from .linear_algebra import cholesky_factor, condition_number, qr_factor
from .linear_systems import explicit_heat_step, solve_tridiagonal
from .monte_carlo import convergence_profile, monte_carlo_expectation, monte_carlo_pi
from .optimization import (
    quadratic_objective,
    solve_long_only_quadratic_program,
    validate_simplex_weights,
)
from .quadrature import composite_simpson, composite_trapezoid
from .root_finding import bisection, newton
from .sde_diagnostics import loglog_convergence_slope, root_mean_square_error

__all__ = [
    "bisection",
    "cholesky_factor",
    "composite_simpson",
    "composite_trapezoid",
    "condition_number",
    "convergence_profile",
    "explicit_heat_step",
    "loglog_convergence_slope",
    "monte_carlo_expectation",
    "monte_carlo_pi",
    "newton",
    "qr_factor",
    "quadratic_objective",
    "root_mean_square_error",
    "solve_long_only_quadratic_program",
    "solve_tridiagonal",
    "validate_simplex_weights",
]
