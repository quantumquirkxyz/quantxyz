"""One-step conditional variance recursion for a GARCH(1,1) model."""

from __future__ import annotations


def next_variance(omega: float, alpha: float, beta: float, shock: float, variance: float) -> float:
    """Compute h_(t+1) = omega + alpha*epsilon_t^2 + beta*h_t."""
    if min(omega, alpha, beta, variance) < 0.0 or alpha + beta >= 1.0:
        raise ValueError("GARCH parameters must be non-negative and covariance-stationary")
    return float(omega + alpha * shock**2 + beta * variance)
