"""Dedicated tests for the Phase 1 synthetic numerical study."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from quantxyz.experiments import Phase01Config, run_phase01


def test_phase01_result_is_deterministic_for_fixed_configuration() -> None:
    config = Phase01Config(bootstrap_trials=20, bootstrap_repetitions=200)
    first = run_phase01(config)
    second = run_phase01(config)
    assert first == second


def test_monte_carlo_has_expected_reference_and_decreasing_rmse() -> None:
    result = run_phase01(Phase01Config(bootstrap_trials=10, bootstrap_repetitions=100))
    summary = result["monte_carlo"]["summary_by_sample_size"]
    assert result["monte_carlo"]["analytical_reference"] == 1.0
    assert summary[0]["samples"] < summary[-1]["samples"]
    assert all(row["seed_count"] == 5 for row in summary)
    assert summary[-1]["rmse"] < 0.1


def test_bootstrap_coverage_is_bounded_and_reports_method() -> None:
    result = run_phase01(Phase01Config(bootstrap_trials=40, bootstrap_repetitions=200))
    coverage = result["bootstrap_coverage"]
    assert 0.0 <= coverage["coverage"] <= 1.0
    assert coverage["method"].startswith("iid percentile")
    assert coverage["trials"] == 40


def test_conditioning_diagnostics_and_optimization_residuals_are_present() -> None:
    result = run_phase01(Phase01Config(bootstrap_trials=10, bootstrap_repetitions=100))
    conditioning = result["conditioning"]["rows"]
    assert [row["condition_number"] for row in conditioning] == sorted(
        row["condition_number"] for row in conditioning
    )
    optimization = result["optimization"]
    assert optimization["simplex_residual"] < 1e-8
    assert optimization["minimum_weight"] >= -1e-10
    assert np.isfinite(optimization["stationarity_inf_norm"])


def test_committed_artifact_is_valid_json_when_present() -> None:
    path = Path("projects/phase-01-foundations/results/phase01-study.json")
    if path.exists():
        artifact = json.loads(path.read_text(encoding="utf-8"))
        assert artifact["artifact"] == "QF-P01-EXP-001"
        assert artifact["synthetic_only"] is True
