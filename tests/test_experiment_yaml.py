from pathlib import Path

import yaml

from quantxyz.experiments.contract import ExperimentContract


def test_foundations_experiment_yaml_satisfies_contract() -> None:
    path = Path(__file__).parents[1] / "projects/foundations-study/experiment.yaml"
    payload = yaml.safe_load(path.read_text(encoding="utf-8"))["experiment"]
    contract = ExperimentContract.from_mapping(payload)
    assert contract.seed == 42
    assert contract.artifact_path.endswith("numerical-error-report.md")
