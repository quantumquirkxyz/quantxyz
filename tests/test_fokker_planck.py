import numpy as np
import pytest

from quantxyz.stochastic.fokker_planck import evolve_density, fokker_planck_rhs


def test_fokker_planck_operator_has_near_zero_mass_drift() -> None:
    grid = np.linspace(-5.0, 5.0, 401)
    density = np.exp(-(grid**2) / 2.0)
    density /= np.sum(density) * (grid[1] - grid[0])
    rhs = fokker_planck_rhs(grid, density, lambda x: -0.5 * x, lambda x: np.ones_like(x))
    mass_rate = np.sum(rhs) * (grid[1] - grid[0])
    assert abs(mass_rate) < 1.0e-10


def test_ou_density_evolution_preserves_mass_and_nonnegativity() -> None:
    grid = np.linspace(-5.0, 5.0, 401)
    initial = np.exp(-((grid - 2.0) ** 2) / 0.1)
    result = evolve_density(
        grid, initial, lambda x: -x, lambda x: np.ones_like(x), dt=1.0e-4, steps=100
    )
    mass = np.sum(result) * (grid[1] - grid[0])
    assert np.isclose(mass, 1.0, atol=1.0e-12)
    assert np.all(result >= 0.0)


def test_fokker_planck_rejects_nonuniform_grid() -> None:
    grid = np.array([-1.0, 0.0, 2.0])
    with pytest.raises(ValueError, match="uniform"):
        fokker_planck_rhs(grid, np.ones(3), lambda x: x, lambda x: x)
