"""Deterministic, bounded portfolio research pipeline.

This module intentionally provides an in-sample research primitive rather than
claiming a live trading edge.  The pipeline makes its assumptions explicit:
prices are positive and aligned by row, returns are simple returns, weights are
long-only and fully invested, and transaction costs are charged on the initial
rebalance from ``previous_weights`` to the optimized portfolio.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from dataclasses import dataclass
from types import MappingProxyType

import numpy as np

Array = np.ndarray


def _finite_matrix(values: Array, name: str, *, min_rows: int = 1) -> Array:
    matrix = np.asarray(values, dtype=float)
    if matrix.ndim != 2 or matrix.shape[0] < min_rows or matrix.shape[1] == 0:
        raise ValueError(f"{name} must be a 2-D matrix with at least {min_rows} rows")
    if not np.isfinite(matrix).all():
        raise ValueError(f"{name} must contain only finite values")
    return matrix


def _finite_vector(values: Array, name: str, length: int | None = None) -> Array:
    vector = np.asarray(values, dtype=float)
    if vector.ndim != 1 or vector.size == 0 or not np.isfinite(vector).all():
        raise ValueError(f"{name} must be a non-empty finite vector")
    if length is not None and vector.size != length:
        raise ValueError(f"{name} must contain exactly {length} values")
    return vector


def _simplex_projection(values: Array) -> Array:
    """Project a vector onto ``{w: w >= 0, sum(w) = 1}``."""
    vector = _finite_vector(values, "values")
    ordered = np.sort(vector)[::-1]
    cumulative = np.cumsum(ordered)
    indices = np.arange(1, vector.size + 1, dtype=float)
    valid = ordered - (cumulative - 1.0) / indices > 0.0
    if not np.any(valid):
        raise ValueError("simplex projection failed")
    rho = int(np.flatnonzero(valid)[-1])
    threshold = (cumulative[rho] - 1.0) / float(rho + 1)
    projected = np.maximum(vector - threshold, 0.0)
    return projected / projected.sum()


def simple_returns(prices: Array) -> Array:
    """Convert a positive price panel into one-period simple returns."""
    panel = _finite_matrix(prices, "prices", min_rows=2)
    if np.any(panel <= 0.0):
        raise ValueError("prices must be strictly positive")
    return panel[1:] / panel[:-1] - 1.0


def regularized_covariance(returns: Array, *, ridge: float = 1e-8) -> Array:
    """Estimate sample covariance and add a non-negative diagonal ridge."""
    observations = _finite_matrix(returns, "returns", min_rows=2)
    if ridge < 0.0 or not np.isfinite(ridge):
        raise ValueError("ridge must be finite and non-negative")
    centered = observations - observations.mean(axis=0)
    covariance = centered.T @ centered / float(observations.shape[0] - 1)
    covariance = (covariance + covariance.T) / 2.0
    covariance += float(ridge) * np.eye(observations.shape[1])
    eigenvalues = np.linalg.eigvalsh(covariance)
    if eigenvalues[0] < -1e-10:
        raise ValueError("covariance must be positive semi-definite")
    return covariance


def optimize_long_only_weights(
    expected_returns: Array,
    covariance: Array,
    *,
    risk_aversion: float = 1.0,
    iterations: int = 2_000,
) -> Array:
    """Solve a bounded mean-variance problem by projected gradient descent.

    The objective is ``mu.T @ w - risk_aversion * w.T @ Sigma @ w`` on the
    long-only unit simplex.  A fixed iteration count and no random state make
    the result deterministic.  This is a research baseline, not a general QP
    solver; callers should validate it against a specialized solver when the
    problem becomes production-critical.
    """
    mu = _finite_vector(expected_returns, "expected_returns")
    sigma = _finite_matrix(covariance, "covariance")
    if sigma.shape != (mu.size, mu.size) or not np.allclose(sigma, sigma.T, atol=1e-12):
        raise ValueError("covariance must be symmetric and match expected_returns")
    if np.linalg.eigvalsh(sigma)[0] < -1e-10:
        raise ValueError("covariance must be positive semi-definite")
    if risk_aversion <= 0.0 or not np.isfinite(risk_aversion):
        raise ValueError("risk_aversion must be finite and positive")
    if not isinstance(iterations, (int, np.integer)) or iterations < 1:
        raise ValueError("iterations must be a positive integer")

    weights = np.full(mu.size, 1.0 / mu.size)
    lipschitz = 2.0 * float(risk_aversion) * max(float(np.linalg.eigvalsh(sigma)[-1]), 1e-12)
    step = 1.0 / lipschitz
    for _ in range(int(iterations)):
        gradient = mu - 2.0 * float(risk_aversion) * (sigma @ weights)
        weights = _simplex_projection(weights + step * gradient)
    return weights


def turnover(previous_weights: Array, target_weights: Array) -> float:
    """Return one-way turnover as half the L1 change in weights."""
    previous = _finite_vector(previous_weights, "previous_weights")
    target = _finite_vector(target_weights, "target_weights", previous.size)
    if np.any(previous < 0.0) or np.any(target < 0.0):
        raise ValueError("weights must be non-negative")
    if not np.isclose(previous.sum(), 1.0, atol=1e-10) or not np.isclose(
        target.sum(), 1.0, atol=1e-10
    ):
        raise ValueError("weights must sum to one")
    return float(0.5 * np.abs(target - previous).sum())


def net_pnl(
    returns: Array,
    weights: Array,
    *,
    initial_value: float = 1.0,
    transaction_cost: float = 0.0,
    previous_weights: Array | None = None,
) -> tuple[Array, float]:
    """Compute period PnL and charge the initial rebalance cost once."""
    observations = _finite_matrix(returns, "returns", min_rows=1)
    portfolio_weights = _finite_vector(weights, "weights", observations.shape[1])
    if np.any(portfolio_weights < 0.0) or not np.isclose(portfolio_weights.sum(), 1.0, atol=1e-10):
        raise ValueError("weights must be non-negative and sum to one")
    if initial_value <= 0.0 or not np.isfinite(initial_value):
        raise ValueError("initial_value must be finite and positive")
    if transaction_cost < 0.0 or not np.isfinite(transaction_cost):
        raise ValueError("transaction_cost must be finite and non-negative")
    if previous_weights is None:
        previous = np.full(portfolio_weights.size, 1.0 / portfolio_weights.size)
    else:
        previous = _finite_vector(previous_weights, "previous_weights", portfolio_weights.size)
    traded_fraction = turnover(previous, portfolio_weights)
    cost = float(initial_value) * float(transaction_cost) * traded_fraction
    pnl = float(initial_value) * (observations @ portfolio_weights)
    pnl = pnl.copy()
    pnl[0] -= cost
    return pnl, cost


def _max_drawdown(equity: Array) -> float:
    peaks = np.maximum.accumulate(equity)
    return float(np.min(equity / peaks - 1.0))


def risk_report(
    pnl: Array, *, initial_value: float = 1.0, confidence: float = 0.95
) -> dict[str, float]:
    """Return deterministic historical risk statistics from period PnL."""
    values = _finite_vector(pnl, "pnl")
    if initial_value <= 0.0 or not np.isfinite(initial_value):
        raise ValueError("initial_value must be finite and positive")
    if not 0.0 < confidence < 1.0 or not np.isfinite(confidence):
        raise ValueError("confidence must lie strictly between zero and one")
    equity = float(initial_value) + np.cumsum(values)
    if np.any(equity <= 0.0):
        raise ValueError("equity must remain positive for drawdown metrics")
    from .risk import expected_shortfall, historical_var

    var = historical_var(values, confidence=confidence)
    return {
        "mean_pnl": float(values.mean()),
        "volatility": float(values.std(ddof=1)) if values.size > 1 else 0.0,
        "sharpe_like": float(values.mean() / values.std(ddof=1))
        if values.size > 1 and values.std(ddof=1) > 0
        else 0.0,
        "historical_var": var,
        "historical_expected_shortfall": expected_shortfall(values, confidence=confidence),
        "max_drawdown": max(0.0, -_max_drawdown(equity)),
        "ending_equity": float(equity[-1]),
    }


def stress_report(
    weights: Array, stress_returns: Array, *, portfolio_value: float = 1.0
) -> dict[str, object]:
    """Evaluate deterministic portfolio losses under supplied stress scenarios."""
    portfolio_weights = _finite_vector(weights, "weights")
    scenarios = _finite_matrix(stress_returns, "stress_returns", min_rows=1)
    if scenarios.shape[1] != portfolio_weights.size:
        raise ValueError("stress_returns columns must match weights")
    if np.any(portfolio_weights < 0.0) or not np.isclose(portfolio_weights.sum(), 1.0, atol=1e-10):
        raise ValueError("weights must be non-negative and sum to one")
    if portfolio_value <= 0.0 or not np.isfinite(portfolio_value):
        raise ValueError("portfolio_value must be finite and positive")
    scenario_pnl = float(portfolio_value) * (scenarios @ portfolio_weights)
    losses = np.maximum(-scenario_pnl, 0.0)
    worst = int(np.argmax(losses))
    return {
        "scenario_pnl": scenario_pnl,
        "losses": losses,
        "worst_scenario_index": worst,
        "worst_loss": float(losses[worst]),
    }


@dataclass(frozen=True)
class ResearchEvidence:
    """Immutable evidence bundle for one deterministic pipeline execution."""

    input_hash: str
    weights: Array
    covariance: Array
    pnl: Array
    transaction_cost_paid: float
    risk: Mapping[str, float]
    stress: Mapping[str, object]
    invariants: Mapping[str, bool]
    fingerprint: str

    def __post_init__(self) -> None:
        """Own mutable inputs and expose read-only nested state."""
        for name in ("weights", "covariance", "pnl"):
            value = np.array(getattr(self, name), copy=True)
            value.setflags(write=False)
            object.__setattr__(self, name, value)
        object.__setattr__(self, "risk", MappingProxyType(dict(self.risk)))
        object.__setattr__(self, "invariants", MappingProxyType(dict(self.invariants)))
        stress = {key: _freeze_evidence_value(value) for key, value in self.stress.items()}
        object.__setattr__(self, "stress", MappingProxyType(stress))

    def __getattribute__(self, name: str) -> object:
        value = object.__getattribute__(self, name)
        if name in {"weights", "covariance", "pnl", "risk", "stress", "invariants"}:
            return _clone_evidence_value(value)
        return value


def _freeze_evidence_value(value: object) -> object:
    if isinstance(value, np.ndarray):
        frozen = np.array(value, copy=True)
        frozen.setflags(write=False)
        return frozen
    if isinstance(value, dict):
        return MappingProxyType({key: _freeze_evidence_value(item) for key, item in value.items()})
    if isinstance(value, list):
        return tuple(_freeze_evidence_value(item) for item in value)
    return value


def _clone_evidence_value(value: object) -> object:
    """Return a detached copy so public access cannot mutate stored evidence."""
    if isinstance(value, np.ndarray):
        clone = np.array(value, copy=True)
        clone.setflags(write=False)
        return clone
    if isinstance(value, Mapping):
        return {key: _clone_evidence_value(item) for key, item in value.items()}
    if isinstance(value, tuple):
        return tuple(_clone_evidence_value(item) for item in value)
    if isinstance(value, list):
        return [_clone_evidence_value(item) for item in value]
    return value


def _hash_payload(payload: object) -> str:
    encoded = json.dumps(
        payload, sort_keys=True, separators=(",", ":"), default=lambda x: np.asarray(x).tolist()
    ).encode()
    return hashlib.sha256(encoded).hexdigest()


def run_portfolio_research(
    prices: Array,
    *,
    stress_returns: Array,
    expected_returns: Array | None = None,
    previous_weights: Array | None = None,
    initial_value: float = 1.0,
    transaction_cost: float = 0.0,
    ridge: float = 1e-8,
    risk_aversion: float = 1.0,
) -> ResearchEvidence:
    """Run the bounded returns-to-risk/stress chain and emit auditable evidence."""
    panel = _finite_matrix(prices, "prices", min_rows=3)
    returns = simple_returns(panel)
    covariance = regularized_covariance(returns, ridge=ridge)
    mu = (
        returns.mean(axis=0)
        if expected_returns is None
        else _finite_vector(expected_returns, "expected_returns", panel.shape[1])
    )
    weights = optimize_long_only_weights(mu, covariance, risk_aversion=risk_aversion)
    pnl, cost = net_pnl(
        returns,
        weights,
        initial_value=initial_value,
        transaction_cost=transaction_cost,
        previous_weights=previous_weights,
    )
    risk = risk_report(pnl, initial_value=initial_value)
    stress = stress_report(weights, stress_returns, portfolio_value=initial_value)
    input_hash = _hash_payload(
        {"prices": panel, "stress_returns": stress_returns, "expected_returns": mu}
    )
    invariants = {
        "weights_on_simplex": bool(
            np.all(weights >= -1e-12) and np.isclose(weights.sum(), 1.0, atol=1e-10)
        ),
        "covariance_symmetric": bool(np.allclose(covariance, covariance.T, atol=1e-12)),
        "pnl_finite": bool(np.isfinite(pnl).all()),
        "stress_finite": bool(np.isfinite(np.asarray(stress["scenario_pnl"])).all()),
        "evidence_input_hashed": bool(len(input_hash) == 64),
    }
    if not all(invariants.values()):
        raise ValueError("portfolio pipeline invariant failed")
    fingerprint = _hash_payload(
        {
            "input_hash": input_hash,
            "weights": weights,
            "covariance": covariance,
            "pnl": pnl,
            "cost": cost,
            "risk": risk,
            "stress": stress,
            "invariants": invariants,
        }
    )
    return ResearchEvidence(
        input_hash=input_hash,
        weights=weights,
        covariance=covariance,
        pnl=pnl,
        transaction_cost_paid=cost,
        risk=risk,
        stress=stress,
        invariants=invariants,
        fingerprint=fingerprint,
    )
