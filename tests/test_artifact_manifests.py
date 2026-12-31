from scripts.validate_artifact_manifests import validate


def test_canonical_manifests_reference_existing_artifacts() -> None:
    assert validate() == []
