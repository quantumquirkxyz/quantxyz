import pytest

from quantxyz.ml.evaluation_contract import (
    REQUIRED_BASELINES,
    REQUIRED_DIAGNOSTICS,
    MLEvaluationContract,
)


def test_complete_ml_contract_contains_required_baselines_and_diagnostics() -> None:
    contract = MLEvaluationContract.complete("net_return", "net return after costs")
    assert contract.baselines == frozenset(REQUIRED_BASELINES)
    assert contract.diagnostics == frozenset(REQUIRED_DIAGNOSTICS)


def test_ml_contract_rejects_missing_baseline() -> None:
    with pytest.raises(ValueError, match="baselines"):
        MLEvaluationContract(
            baselines=frozenset(),
            diagnostics=frozenset(REQUIRED_DIAGNOSTICS),
            primary_metric="accuracy",
            economic_estimand="return",
            leakage_controls=frozenset({"purging", "embargo"}),
        )


def test_ml_contract_rejects_missing_leakage_control() -> None:
    with pytest.raises(ValueError, match="leakage"):
        MLEvaluationContract(
            baselines=frozenset(REQUIRED_BASELINES),
            diagnostics=frozenset(REQUIRED_DIAGNOSTICS),
            primary_metric="accuracy",
            economic_estimand="return",
            leakage_controls=frozenset({"purging"}),
        )
