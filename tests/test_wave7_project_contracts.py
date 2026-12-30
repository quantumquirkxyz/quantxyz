"""Contract tests for the six guided projects.

These tests check the educational platform itself: every project has the same
minimum reproducibility surface before a learner begins extending it.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).parents[1] / "projects"
PROJECTS = tuple(
    sorted(
        path
        for path in PROJECT_ROOT.iterdir()
        if path.is_dir() and path.name != "foundations-study"
    )
)
REQUIRED = (
    "README.md",
    "math-walkthrough.md",
    "data-contract.yaml",
    "protocol.md",
    "research-question.md",
    "src/project.py",
    "tests/test_project.py",
    "notebooks/01_project_lab.ipynb",
)


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_has_required_artifacts(project: Path) -> None:
    missing = [relative for relative in REQUIRED if not (project / relative).is_file()]
    assert not missing, f"{project.name} is missing {missing}"


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_contract_declares_seed_and_units(project: Path) -> None:
    contract = (project / "data-contract.yaml").read_text()
    assert "seed: 20261230" in contract
    assert "units: explicit" in contract
    assert "point_in_time: true" in contract


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_readme_states_research_controls(project: Path) -> None:
    readme = (project / "README.md").read_text().lower()
    for marker in (
        "objective",
        "research protocol",
        "limitations",
        "reproduction",
        "failure modes",
    ):
        assert marker in readme


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_notebook_is_executed_and_visual(project: Path) -> None:
    notebook = json.loads((project / "notebooks/01_project_lab.ipynb").read_text())
    code_cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
    assert code_cells
    assert all(cell["execution_count"] == 1 for cell in code_cells)
    assert any(
        any(key in output.get("data", {}) for key in ("image/svg+xml", "image/png"))
        for cell in code_cells
        for output in cell.get("outputs", [])
    )


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_source_imports_production_code(project: Path) -> None:
    source = (project / "src/project.py").read_text()
    assert "quantxyz" in source
    assert "def " in source


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_test_is_not_empty(project: Path) -> None:
    source = (project / "tests/test_project.py").read_text()
    assert "def test_" in source
    assert "assert " in source


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_math_walkthrough_has_assumptions(project: Path) -> None:
    text = (project / "math-walkthrough.md").read_text().lower()
    assert "units" in text
    assert "assumption" in text


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_protocol_requires_pre_registration(project: Path) -> None:
    text = (project / "protocol.md").read_text().lower()
    assert "hypothesis" in text
    assert "seed" in text


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_notebook_mentions_limitations(project: Path) -> None:
    notebook = json.loads((project / "notebooks/01_project_lab.ipynb").read_text())
    markdown = "".join(
        part
        for cell in notebook["cells"]
        if cell["cell_type"] == "markdown"
        for part in cell["source"]
    ).lower()
    assert "limitations" in markdown
    assert "synthetic" in markdown


@pytest.mark.parametrize("project", PROJECTS, ids=lambda path: path.name)
def test_guided_project_has_an_extension_path(project: Path) -> None:
    assert "extensions" in (project / "README.md").read_text().lower()
