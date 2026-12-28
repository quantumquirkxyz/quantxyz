"""Simulation of elementary continuous-time stochastic processes.

The simulators use an exact grid representation for Brownian motion and the
exact log-Euler transition for geometric Brownian motion. They do not claim
that a finite grid reproduces continuous paths between observation times.
"""

from __future__ import annotations

import numpy as np

ArrayGenerator = np.random.Generator


def _validate_grid(n_steps: int, horizon: float, n_paths: int) -> None:
    if isinstance(n_steps, bool) or n_steps < 1:
        raise ValueError("n_steps must be a positive integer")
    if not isinstance(n_steps, (int, np.integer)):
        raise TypeError("n_steps must be an integer")
    if not np.isfinite(horizon) or horizon <= 0.0:
        raise ValueError("horizon must be finite and positive")
    if isinstance(n_paths, bool) or n_paths < 1:
        raise ValueError("n_paths must be a positive integer")
    if not isinstance(n_paths, (int, np.integer)):
        raise TypeError("n_paths must be an integer")


def _resolve_rng(
    *, seed: int | None, rng: ArrayGenerator | None
) -> ArrayGenerator:
    if seed is not None and rng is not None:
        raise ValueError("provide either seed or rng, not both")
    if seed is not None and (isinstance(seed, bool) or not isinstance(seed, (int, np.integer))):
        raise ValueError("seed must be an integer or None")
    return rng if rng is not None else np.random.default_rng(seed)


def _increments(
    *, n_steps: int, horizon: float, n_paths: int, rng: ArrayGenerator
) -> tuple[np.ndarray, np.ndarray]:
    dt = horizon / n_steps
    times = np.linspace(0.0, horizon, n_steps + 1)
    increments = np.sqrt(dt) * rng.standard_normal((n_steps, n_paths))
    return times, increments


def brownian_motion(
    *,
    n_steps: int,
    horizon: float,
    n_paths: int = 1,
    seed: int | None = None,
    rng: ArrayGenerator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Simulate standard Brownian motion on an equally spaced time grid.

    Parameters
    ----------
    n_steps:
        Number of time intervals. The returned path has ``n_steps + 1`` rows.
    horizon:
        Terminal time, in the time unit chosen by the caller.
    n_paths:
        Number of independent paths returned as columns.
    seed, rng:
        Reproducibility controls. Supply at most one. ``rng`` is useful when
        this process is part of a larger deterministic simulation.

    Returns
    -------
    times, paths:
        ``times`` has shape ``(n_steps + 1,)`` and ``paths`` has shape
        ``(n_steps + 1, n_paths)``. The first row of ``paths`` is zero.

    Notes
    -----
    On the grid, increments are independent Gaussian variables with variance
    ``dt``. The implementation therefore represents the exact finite-dimensional
    distribution at grid points, not a numerically interpolated continuous path.
    """
    _validate_grid(n_steps, horizon, n_paths)
    generator = _resolve_rng(seed=seed, rng=rng)
    times, increments = _increments(
        n_steps=n_steps, horizon=horizon, n_paths=n_paths, rng=generator
    )
    paths = np.vstack((np.zeros((1, n_paths)), np.cumsum(increments, axis=0)))
    return times, paths


def geometric_brownian_motion(
    *,
    initial_value: float,
    drift: float,
    volatility: float,
    n_steps: int,
    horizon: float,
    n_paths: int = 1,
    seed: int | None = None,
    rng: ArrayGenerator | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    r"""Simulate geometric Brownian motion using its exact grid transition.

    The process solves

    .. math:: dS_t = \mu S_t\,dt + \sigma S_t\,dW_t,

    and is simulated at grid points as

    .. math:: S_{t+dt}=S_t\exp((\mu-\tfrac12\sigma^2)dt+\sigma\sqrt{dt}Z).

    ``volatility`` must be non-negative. The returned values are strictly
    positive when ``initial_value`` is positive. This simulator is not a
    calibration or trading model; its parameters are user-supplied assumptions.
    """
    _validate_grid(n_steps, horizon, n_paths)
    if not np.isfinite(initial_value) or initial_value <= 0.0:
        raise ValueError("initial_value must be finite and positive")
    if not np.isfinite(drift):
        raise ValueError("drift must be finite")
    if not np.isfinite(volatility) or volatility < 0.0:
        raise ValueError("volatility must be finite and non-negative")

    generator = _resolve_rng(seed=seed, rng=rng)
    times, brownian_increments = _increments(
        n_steps=n_steps, horizon=horizon, n_paths=n_paths, rng=generator
    )
    dt = horizon / n_steps
    log_increments = (drift - 0.5 * volatility**2) * dt + volatility * brownian_increments
    log_paths = np.vstack((np.zeros((1, n_paths)), np.cumsum(log_increments, axis=0)))
    paths = initial_value * np.exp(log_paths)
    return times, paths
