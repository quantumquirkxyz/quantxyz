from pathlib import Path

import yaml

from scripts.validate_artifact_manifests import validate

ROOT = Path(__file__).resolve().parents[1]


def test_canonical_manifests_reference_existing_artifacts() -> None:
    assert validate() == []


def test_manifests_use_unique_canonical_module_ids() -> None:
    manifests = sorted(ROOT.glob("lectures/*/artifact-manifest.yaml"))
    assert len(manifests) == 14
    for path in manifests:
        manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
        ids = [module["id"] for module in manifest["modules"]]
        assert ids == sorted(ids, key=lambda value: int(value.rsplit(".", 1)[1]))
        assert len(ids) == len(set(ids))
        assert all(
            module["id"].startswith(f"{manifest['module_id']}.") for module in manifest["modules"]
        )


def test_module_contract_declares_reproducibility_fields() -> None:
    for path in ROOT.glob("lectures/*/artifact-manifest.yaml"):
        manifest = yaml.safe_load(path.read_text(encoding="utf-8"))
        for module in manifest["modules"]:
            required = {
                "theory_note",
                "notebook",
                "implementation",
                "tests",
                "tolerance",
                "status_gates",
            }
            assert required <= set(module)
            assert module["tolerance"]["absolute"] > 0
            assert module["tolerance"]["relative"] > 0
