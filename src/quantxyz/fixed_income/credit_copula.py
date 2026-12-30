"""One-factor Gaussian copula default and tranche-loss calculations."""

from __future__ import annotations

import numpy as np
from scipy.stats import norm


def simulate_one_factor_defaults(
    default_probabilities: np.ndarray,
    correlation: float,
    simulations: int,
    rng: np.random.Generator,
) -> np.ndarray:
    """Simulate correlated Bernoulli defaults through a Gaussian latent factor."""
    probabilities = np.asarray(default_probabilities, dtype=float)
    if probabilities.ndim != 1 or not probabilities.size or not np.isfinite(probabilities).all():
        raise ValueError("default probabilities must be a non-empty finite vector")
    if np.any((probabilities <= 0) | (probabilities >= 1)):
        raise ValueError("default probabilities must lie strictly between zero and one")
    if not 0 <= correlation < 1 or simulations < 1:
        raise ValueError("correlation must lie in [0, 1) and simulations must be positive")
    factor = rng.normal(size=simulations)[:, None]
    idiosyncratic = rng.normal(size=(simulations, probabilities.size))
    latent = np.sqrt(correlation) * factor + np.sqrt(1 - correlation) * idiosyncratic
    thresholds = norm.ppf(probabilities)[None, :]
    return latent <= thresholds


def tranche_expected_loss(
    defaults: np.ndarray,
    notionals: np.ndarray,
    attachment: float,
    detachment: float,
    recovery_rate: float = 0.4,
) -> float:
    """Return expected loss fraction of a tranche under simulated defaults."""
    events = np.asarray(defaults, dtype=bool)
    values = np.asarray(notionals, dtype=float)
    if events.ndim != 2 or values.ndim != 1 or events.shape[1] != values.size:
        raise ValueError("defaults must be simulations by obligor and notionals must align")
    if not np.isfinite(values).all() or np.any(values <= 0):
        raise ValueError("notionals must be positive and finite")
    if not 0 <= attachment < detachment <= 1 or not 0 <= recovery_rate <= 1:
        raise ValueError("invalid attachment, detachment, or recovery")
    portfolio_loss = ((1.0 - recovery_rate) * events * values).sum(axis=1) / values.sum()
    tranche_width = detachment - attachment
    tranche_loss = np.clip(portfolio_loss - attachment, 0.0, tranche_width) / tranche_width
    return float(tranche_loss.mean())
