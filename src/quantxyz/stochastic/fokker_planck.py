"""Finite-volume helpers for one-dimensional Langevin/Fokker--Planck models."""

from __future__ import annotations

from collections.abc import Callable

import numpy as np


def fokker_planck_rhs(
    grid: np.ndarray,
    density: np.ndarray,
    drift: Callable[[np.ndarray], np.ndarray],
    diffusion: Callable[[np.ndarray], np.ndarray],
) -> np.ndarray:
    """Compute a conservative finite-volume RHS on a uniform grid.

    The convention is ``dX = a(X) dt + b(X) dW`` and
    ``dp/dt = -d(a p)/dx + 0.5 d²(b² p)/dx²``. Zero boundary fluxes are
    imposed, so the semi-discrete operator conserves total mass up to roundoff.
    """
    if grid.ndim != 1 or density.ndim != 1 or grid.size != density.size:
        raise ValueError("grid and density must be one-dimensional with equal size")
    if grid.size < 3 or not np.all(np.diff(grid) > 0):
        raise ValueError("grid must contain at least three strictly increasing points")
    dx = float(grid[1] - grid[0])
    if not np.allclose(np.diff(grid), dx):
        raise ValueError("grid must be uniform")
    a = np.asarray(drift(grid), dtype=float)
    b2 = np.asarray(diffusion(grid), dtype=float) ** 2
    if np.any(b2 < 0):
        raise ValueError("diffusion square must be non-negative")
    conserved = b2 * density
    face_flux = 0.5 * (a[:-1] * density[:-1] + a[1:] * density[1:])
    face_flux -= 0.5 * (conserved[1:] - conserved[:-1]) / dx
    flux_with_boundaries = np.concatenate(([0.0], face_flux, [0.0]))
    return -(flux_with_boundaries[1:] - flux_with_boundaries[:-1]) / dx


def evolve_density(
    grid: np.ndarray,
    initial_density: np.ndarray,
    drift: Callable[[np.ndarray], np.ndarray],
    diffusion: Callable[[np.ndarray], np.ndarray],
    dt: float,
    steps: int,
) -> np.ndarray:
    """Advance density with explicit Euler and renormalize finite-domain mass."""
    if dt <= 0 or steps < 1:
        raise ValueError("dt must be positive and steps must be at least one")
    density = np.asarray(initial_density, dtype=float).copy()
    dx = float(grid[1] - grid[0])
    if np.any(density < 0):
        raise ValueError("initial density must be non-negative")
    mass = float(np.sum(density) * dx)
    if mass <= 0:
        raise ValueError("initial density must have positive mass")
    density /= mass
    for _ in range(steps):
        density += dt * fokker_planck_rhs(grid, density, drift, diffusion)
        density = np.maximum(density, 0.0)
        density /= float(np.sum(density) * dx)
    return density
