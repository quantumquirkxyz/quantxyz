import pytest

from quantxyz.financial_engineering.pipeline import run_evidence_pipeline


def test_evidence_pipeline_chains_outputs_and_is_reproducible() -> None:
    steps = (
        (
            "cash_flow",
            lambda _: {"cash": 100.0},
            "USD",
            {"finite": lambda o: o["cash"] > 0},
            ("T07-001",),
        ),
        (
            "discount",
            lambda state: {"pv": state["cash"] / 1.1},
            "USD",
            {"positive": lambda o: o["pv"] > 0},
            ("T07-002",),
        ),
    )

    first = run_evidence_pipeline(steps, {})
    second = run_evidence_pipeline(steps, {})

    assert first[-1].output["pv"] == pytest.approx(100 / 1.1)
    assert first[-1].fingerprint == second[-1].fingerprint
    assert first[-1].input_hash != first[0].input_hash


def test_evidence_pipeline_rejects_failed_invariant() -> None:
    steps = (
        (
            "bad",
            lambda _: {"value": -1},
            "USD",
            {"positive": lambda o: o["value"] > 0},
            ("T07-003",),
        ),
    )
    with pytest.raises(ValueError, match="invariant failed"):
        run_evidence_pipeline(steps, {})
