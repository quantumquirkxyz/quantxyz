"""Execute the Phase 1 Monte Carlo, bootstrap, and optimization demonstrations.

This is an educational, data-free artifact. It prints JSON metrics to stdout and
does not write results to the repository. Run it from the repository root after
installing the package with ``python -m pip install -e .``.
"""

from __future__ import annotations

import json
from typing import Any

import numpy as np
from scipy.optimize import minimize

from quantxyz.portfolio import portfolio_return, portfolio_variance, validate_weights
from quantxyz.statistics import bootstrap_mean_interval, sample_mean

SEED = 42


def monte_carlo_demo(*, seed: int = SEED) -> dict[str, Any]:
    """Estimate E[X^2] for X ~ N(0, 1) at increasing sample sizes.

    The analytical reference is one. The observed errors are measurements from
    this run, not theoretical guarantees.
    """

    rng = np.random.default_rng(seed)
    sample_sizes = (128, 512, 2_048, 8_192)
    estimates: list[dict[str, float | int]] = []
    reference = 1.0
    for size in sample_sizes:
        values = rng.standard_normal(size)
        estimate = float(np.mean(values**2))
        standard_error = float(np.std(values**2, ddof=1) / np.sqrt(size))
        estimates.append(
            {
                "samples": size,
                "estimate": estimate,
                "absolute_error": abs(estimate - reference),
                "standard_error": standard_error,
            }
        )
    return {
        "seed": seed,
        "target": "E[X^2], X ~ N(0, 1)",
        "reference": reference,
        "runs": estimates,
    }


def bootstrap_demo(*, seed: int = SEED) -> dict[str, Any]:
    """Construct a reproducible percentile bootstrap interval for a mean."""

    rng = np.random.default_rng(seed)
    observations = rng.normal(loc=0.25, scale=1.0, size=256)
    interval = bootstrap_mean_interval(observations, repetitions=2_000, confidence=0.95, seed=seed)
    return {
        "seed": seed,
        "observations": int(observations.size),
        "sample_mean": sample_mean(observations),
        "confidence": 0.95,
        "interval": {"lower": interval[0], "upper": interval[1]},
        "method": "iid percentile bootstrap for the sample mean",
        "limitation": "This iid bootstrap is not a time-series dependence method.",
    }


def optimization_demo() -> dict[str, Any]:
    """Solve a small long-only quadratic allocation problem.

    The objective is

        0.5 * risk_aversion * w.T @ Sigma @ w - mu.T @ w,

    subject to w >= 0 and sum(w) = 1. The result is checked independently
    against the portfolio invariants after the optimizer returns.
    """

    expected_returns = np.array([0.08, 0.10, 0.06], dtype=float)
    covariance = np.array(
        [[0.040, 0.006, 0.002], [0.006, 0.050, 0.004], [0.002, 0.004, 0.020]],
        dtype=float,
    )
    risk_aversion = 3.0

    def objective(weights: np.ndarray) -> float:
        return float(
            0.5 * risk_aversion * portfolio_variance(weights, covariance)
            - portfolio_return(weights, expected_returns)
        )

    result = minimize(
        objective,
        x0=np.full(expected_returns.size, 1.0 / expected_returns.size),
        method="SLSQP",
        bounds=[(0.0, 1.0)] * expected_returns.size,
        constraints={"type": "eq", "fun": lambda weights: float(np.sum(weights) - 1.0)},
        options={"ftol": 1e-12, "maxiter": 500},
    )
    if not result.success:
        raise RuntimeError(f"quadratic optimization failed: {result.message}")

    weights = np.asarray(result.x, dtype=float)
    validate_weights(weights)
    return {
        "risk_aversion": risk_aversion,
        "expected_returns": expected_returns.tolist(),
        "weights": weights.tolist(),
        "objective": objective(weights),
        "portfolio_return": portfolio_return(weights, expected_returns),
        "portfolio_variance": portfolio_variance(weights, covariance),
        "constraint_sum_error": abs(float(weights.sum()) - 1.0),
        "minimum_weight": float(weights.min()),
        "optimizer_iterations": int(result.nit),
    }


def main() -> None:
    """Run all demonstrations and emit one machine-readable document."""

    output = {
        "artifact": "QF-P01-EDU-001",
        "description": "Phase 1 synthetic demonstrations",
        "synthetic_only": True,
        "monte_carlo": monte_carlo_demo(),
        "bootstrap": bootstrap_demo(),
        "optimization": optimization_demo(),
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
