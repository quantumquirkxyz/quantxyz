from __future__ import annotations

import numpy as np

from quantxyz.hedging.risk_hedging import cvar, entropic_risk, hedging_error
from quantxyz.ml.conformal import (
    absolute_residual_scores,
    empirical_coverage,
    prediction_interval,
)
from quantxyz.stochastic.fractional import (
    estimate_hurst,
    fbm_covariance,
    rough_bergomi_variance,
    simulate_fractional_brownian,
)


def test_fractional_covariance_and_path_are_well_formed() -> None:
    assert fbm_covariance(1.0, 1.0, 0.5) == 1.0
    times, path = simulate_fractional_brownian(32, 1.0, 0.1, seed=7)
    assert times.shape == path.shape == (33,)
    assert np.isfinite(path).all()
    assert 0.0 <= estimate_hurst(path, max_lag=4) <= 1.0
    variance = rough_bergomi_variance(path, 0.04, 0.1, 1.5)
    assert np.all(variance > 0.0)


def test_risk_hedging_measures_penalize_large_losses() -> None:
    losses = np.array([-0.1, 0.2, 0.4, 1.0])
    assert cvar(losses, 0.75) == 1.0
    assert entropic_risk(losses, 1.0) > losses.mean()
    error = hedging_error(np.ones(3), np.zeros(3), np.ones(3), transaction_cost=0.01)
    assert np.allclose(error, 1.0)


def test_split_conformal_interval_and_coverage() -> None:
    scores = absolute_residual_scores(np.array([1.0, 2.0, 3.0]), np.array([1.1, 1.8, 3.2]))
    lower, upper = prediction_interval(np.array([2.0, 2.5]), scores, alpha=0.1)
    assert np.all(lower <= upper)
    assert empirical_coverage(np.array([2.0, 2.7]), lower, upper) == 1.0
