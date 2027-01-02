import pytest

from quantxyz.experiments import ValidationArtifact


def _artifact(**overrides: object) -> ValidationArtifact:
    payload: dict[str, object] = {
        "experiment_id": "exp-001",
        "dataset_id": "dataset-001",
        "dataset_hash": "sha256:dataset",
        "code_revision": "abc123",
        "config_hash": "sha256:config",
        "artifact_path": "artifacts/exp-001.json",
        "evidence_level": "walk_forward",
        "primary_metric": "net_sharpe",
        "metrics": {"net_sharpe": 0.8, "max_drawdown": 0.12},
        "temporal_method": "purged_walk_forward",
        "cost_model": "spread_plus_slippage",
        "leakage_controls": frozenset({"point_in_time_features", "untouched_test"}),
    }
    payload.update(overrides)
    return ValidationArtifact(**payload)  # type: ignore[arg-type]


def test_validation_artifact_serializes_provenance_and_controls() -> None:
    artifact = _artifact()

    payload = artifact.to_dict()

    assert payload["dataset_hash"] == "sha256:dataset"
    assert payload["evidence_level"] == "walk_forward"
    assert payload["leakage_controls"] == ["point_in_time_features", "untouched_test"]


def test_out_of_sample_requires_untouched_test_control() -> None:
    with pytest.raises(ValueError, match="untouched_test"):
        _artifact(leakage_controls=frozenset({"point_in_time_features"}))


def test_independent_reproduction_requires_artifact() -> None:
    with pytest.raises(ValueError, match="reproduction artifact"):
        _artifact(evidence_level="independently_reproduced")


def test_primary_metric_must_be_finite_and_declared() -> None:
    with pytest.raises(ValueError, match="primary_metric"):
        _artifact(metrics={"max_drawdown": 0.12})


def test_artifact_snapshots_mutable_inputs() -> None:
    metrics = {"net_sharpe": 0.8}
    controls = {"point_in_time_features"}
    artifact = _artifact(
        evidence_level="in_sample",
        metrics=metrics,
        leakage_controls=controls,
    )

    metrics.clear()
    controls.clear()

    assert artifact.to_dict()["metrics"] == {"net_sharpe": 0.8}
    assert artifact.to_dict()["leakage_controls"] == ["point_in_time_features"]
    with pytest.raises(TypeError):
        artifact.metrics["new_metric"] = 1.0  # type: ignore[index]
