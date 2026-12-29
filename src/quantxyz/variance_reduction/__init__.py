"""Variance-reduction estimators with explicit standard errors."""

from .estimators import (
    ControlVariateResult,
    antithetic_expectation,
    control_variate_expectation,
)

__all__ = ["ControlVariateResult", "antithetic_expectation", "control_variate_expectation"]
