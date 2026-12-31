"""Validation contract for financial machine-learning studies."""

from __future__ import annotations

from dataclasses import dataclass

REQUIRED_BASELINES = (
    "null",
    "linear",
    "regularized_linear",
    "nonlinear",
    "probabilistic_interval",
    "cost_adjusted",
    "regime_stress",
)
REQUIRED_DIAGNOSTICS = (
    "calibration",
    "prediction_intervals",
    "conformal",
    "class_imbalance",
    "drift",
    "feature_stability",
    "permutation_importance",
    "shap_caveat",
    "bootstrap_ci",
    "nested_time_series_cv",
    "multiple_testing",
)


@dataclass(frozen=True)
class MLEvaluationContract:
    baselines: frozenset[str]
    diagnostics: frozenset[str]
    primary_metric: str
    economic_estimand: str
    leakage_controls: frozenset[str]

    def __post_init__(self) -> None:
        missing_baselines = set(REQUIRED_BASELINES) - self.baselines
        if missing_baselines:
            raise ValueError(f"missing ML baselines: {sorted(missing_baselines)}")
        missing_diagnostics = set(REQUIRED_DIAGNOSTICS) - self.diagnostics
        if missing_diagnostics:
            raise ValueError(f"missing ML diagnostics: {sorted(missing_diagnostics)}")
        if not self.primary_metric.strip() or not self.economic_estimand.strip():
            raise ValueError("primary metric and economic estimand are required")
        if "purging" not in self.leakage_controls or "embargo" not in self.leakage_controls:
            raise ValueError("purging and embargo leakage controls are required")

    @classmethod
    def complete(cls, primary_metric: str, economic_estimand: str) -> MLEvaluationContract:
        return cls(
            baselines=frozenset(REQUIRED_BASELINES),
            diagnostics=frozenset(REQUIRED_DIAGNOSTICS),
            primary_metric=primary_metric,
            economic_estimand=economic_estimand,
            leakage_controls=frozenset({"purging", "embargo", "point_in_time_features"}),
        )
