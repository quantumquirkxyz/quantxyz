"""Phase 1 numerical study: uncertainty, conditioning, and optimization.

The study is deliberately synthetic.  It measures numerical/statistical
properties of known constructions and makes no claim about market data or
trading performance.  All random draws are generated from explicit seeds and
the returned object contains the complete configuration needed to reproduce it.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

import numpy as np

from quantxyz.core.reproducibility import configuration_hash, environment_snapshot
from quantxyz.numerics.linear_algebra import condition_number
from quantxyz.numerics.optimization import quadratic_objective, solve_long_only_quadratic_program
from quantxyz.statistics.bootstrap import bootstrap_mean_interval


@dataclass(frozen=True)
class Phase01Config:
    """Frozen protocol parameters for the synthetic Phase 1 study."""

    monte_carlo_sizes: tuple[int, ...] = (256, 1_024, 4_096, 16_384)
    monte_carlo_seeds: tuple[int, ...] = (7, 19, 43, 101, 211)
    bootstrap_trials: int = 300
    bootstrap_repetitions: int = 1_000
    bootstrap_sample_size: int = 64
    bootstrap_confidence: float = 0.95
    bootstrap_seed: int = 17
    optimization_tolerance: float = 1e-10


def _monte_carlo(config: Phase01Config) -> dict[str, Any]:
    """Estimate ``E[X^2]`` for standard normal X across seeds and sizes."""
    rows: list[dict[str, Any]] = []
    for seed in config.monte_carlo_seeds:
        rng = np.random.default_rng(seed)
        for size in config.monte_carlo_sizes:
            values = rng.standard_normal(size) ** 2
            estimate = float(values.mean())
            rows.append(
                {
                    "seed": seed,
                    "samples": size,
                    "estimate": estimate,
                    "absolute_error": abs(estimate - 1.0),
                    "standard_error": float(values.std(ddof=1) / np.sqrt(size)),
                }
            )
    summary: list[dict[str, Any]] = []
    for size in config.monte_carlo_sizes:
        subset = [row for row in rows if row["samples"] == size]
        errors = np.asarray([row["absolute_error"] for row in subset], dtype=float)
        estimates = np.asarray([row["estimate"] for row in subset], dtype=float)
        summary.append(
            {
                "samples": size,
                "seed_count": len(subset),
                "mean_estimate": float(estimates.mean()),
                "rmse": float(np.sqrt(np.mean((estimates - 1.0) ** 2))),
                "mean_absolute_error": float(errors.mean()),
                "theoretical_rmse_order": "O(n^-1/2)",
            }
        )
    return {
        "estimand": "E[X^2] for X ~ Normal(0, 1)",
        "analytical_reference": 1.0,
        "rows": rows,
        "summary_by_sample_size": summary,
        "assumptions": ["independent draws within each seed", "finite-variance iid estimator"],
    }


def _bootstrap(config: Phase01Config) -> dict[str, Any]:
    """Estimate percentile-bootstrap coverage for a known Gaussian mean."""
    true_mean = 0.25
    rng = np.random.default_rng(config.bootstrap_seed)
    covered = 0
    widths: list[float] = []
    examples: list[dict[str, float | int]] = []
    for trial in range(config.bootstrap_trials):
        sample = rng.normal(true_mean, 1.0, size=config.bootstrap_sample_size)
        lower, upper = bootstrap_mean_interval(
            sample,
            repetitions=config.bootstrap_repetitions,
            confidence=config.bootstrap_confidence,
            seed=config.bootstrap_seed + trial,
        )
        is_covered = lower <= true_mean <= upper
        covered += int(is_covered)
        widths.append(upper - lower)
        if trial < 5:
            examples.append(
                {"trial": trial, "lower": lower, "upper": upper, "covered": int(is_covered)}
            )
    return {
        "estimand": "Gaussian population mean",
        "true_mean": true_mean,
        "trials": config.bootstrap_trials,
        "coverage": covered / config.bootstrap_trials,
        "target_coverage": config.bootstrap_confidence,
        "absolute_coverage_error": abs(
            covered / config.bootstrap_trials - config.bootstrap_confidence
        ),
        "mean_interval_width": float(np.mean(widths)),
        "examples": examples,
        "method": "iid percentile bootstrap for the arithmetic mean",
        "assumptions": [
            "observations are iid Gaussian",
            "population variance is one",
            "coverage is Monte Carlo estimated",
        ],
        "limitation": "This is not valid evidence for dependent financial time series without a dependence-aware bootstrap.",
    }


def _conditioning() -> dict[str, Any]:
    """Compare solve residuals for diagonal systems with increasing condition."""
    rows: list[dict[str, float | str]] = []
    for smallest in (1e-2, 1e-6, 1e-10, 1e-14):
        matrix = np.diag([1.0, smallest])
        truth = np.array([1.0, -2.0])
        rhs = matrix @ truth
        solution = np.linalg.solve(matrix, rhs)
        residual = np.linalg.norm(matrix @ solution - rhs, ord=2)
        rows.append(
            {
                "smallest_diagonal": smallest,
                "condition_number": condition_number(matrix),
                "relative_solution_error": float(
                    np.linalg.norm(solution - truth) / np.linalg.norm(truth)
                ),
                "relative_residual": float(residual / np.linalg.norm(rhs)),
                "diagnostic": "conditioning amplifies perturbations; residual alone is insufficient",
            }
        )
    return {
        "system": "A = diag(1, epsilon), x = (1, -2), b = A x",
        "rows": rows,
        "assumptions": ["double-precision arithmetic", "exactly represented diagonal construction"],
    }


def _optimization(config: Phase01Config) -> dict[str, Any]:
    """Solve a convex simplex program and report feasibility/KKT residuals."""
    covariance = np.array([[0.040, 0.006, 0.002], [0.006, 0.050, 0.004], [0.002, 0.004, 0.020]])
    expected_returns = np.array([0.08, 0.10, 0.06])
    risk_aversion = 3.0
    weights = solve_long_only_quadratic_program(
        covariance,
        expected_returns,
        risk_aversion=risk_aversion,
        tolerance=config.optimization_tolerance,
    )
    gradient = risk_aversion * covariance @ weights - expected_returns
    active = weights > 1e-8
    # For active variables, stationarity requires one common equality multiplier.
    multiplier = float(-gradient[active].mean()) if np.any(active) else 0.0
    stationarity = gradient + multiplier
    complementarity = np.minimum(weights, np.maximum(gradient + multiplier, 0.0))
    return {
        "objective": quadratic_objective(weights, covariance, expected_returns, risk_aversion),
        "weights": weights.tolist(),
        "simplex_residual": abs(float(weights.sum()) - 1.0),
        "minimum_weight": float(weights.min()),
        "stationarity_inf_norm": float(np.max(np.abs(stationarity[active])))
        if np.any(active)
        else 0.0,
        "complementarity_inf_norm": float(np.max(np.abs(complementarity))),
        "risk_aversion": risk_aversion,
        "assumptions": [
            "long-only unit simplex",
            "symmetric positive-definite covariance",
            "quadratic objective",
        ],
        "limitation": "Synthetic optimization feasibility is not portfolio performance evidence.",
    }


def run_phase01(config: Phase01Config | None = None) -> dict[str, Any]:
    """Run all Phase 1 experiments and return JSON-serializable results."""
    selected = config or Phase01Config()
    config_dict = asdict(selected)
    return {
        "artifact": "QF-P01-EXP-001",
        "protocol": "projects/phase-01-foundations/protocol.md",
        "synthetic_only": True,
        "configuration": config_dict,
        "configuration_hash": configuration_hash(config_dict),
        "environment": environment_snapshot(),
        "monte_carlo": _monte_carlo(selected),
        "bootstrap_coverage": _bootstrap(selected),
        "conditioning": _conditioning(),
        "optimization": _optimization(selected),
        "interpretation_boundary": "Results characterize numerical procedures on synthetic inputs; they do not establish a market edge or trading suitability.",
    }
