import pytest

from quantxyz.experiments.contract import ExperimentContract


def payload() -> dict[str, object]:
    return {
        "hypothesis": "A volatility signal predicts next-period risk after costs.",
        "estimand": "net next-period return conditional on signal quintile",
        "universe": "point-in-time liquid synthetic assets",
        "data_cutoff": "2024-01-01T00:00:00Z",
        "features_available_at_decision_time": True,
        "data_source": "synthetic fixture",
        "allowed_transformations": ["lag", "rank"],
        "transaction_cost_model": "10 bps per notional turnover",
        "slippage_model": "square-root impact",
        "latency_assumption": "one bar",
        "survivorship_bias_check": "point-in-time universe",
        "benchmark": "zero-return and equal-weight",
        "validation": {"method": "walk_forward", "purging": True, "embargo": "one bar"},
        "multiple_testing_control": "Benjamini-Hochberg FDR",
        "capacity_limit": "5% ADV",
        "stress_tests": ["cost shock", "volatility shock"],
        "falsification_test": "effect vanishes after cost shock",
        "failed_experiments_log": "research/failed-experiments.md",
    }


def test_experiment_contract_requires_research_controls() -> None:
    contract = ExperimentContract.from_mapping(payload())
    assert contract.validation.method == "walk_forward"
    assert contract.features_available_at_decision_time


@pytest.mark.parametrize("field", ["hypothesis", "estimand", "benchmark"])
def test_experiment_contract_rejects_missing_claims(field: str) -> None:
    values = payload()
    values[field] = ""
    with pytest.raises(ValueError, match=field):
        ExperimentContract.from_mapping(values)


def test_experiment_contract_rejects_unpurged_or_unavailable_features() -> None:
    values = payload()
    values["features_available_at_decision_time"] = False
    with pytest.raises(ValueError, match="available"):
        ExperimentContract.from_mapping(values)
    values = payload()
    values["validation"] = {"method": "random_split", "purging": False, "embargo": "none"}
    with pytest.raises(ValueError, match="purging"):
        ExperimentContract.from_mapping(values)
