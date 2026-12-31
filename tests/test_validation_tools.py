"""Focused regression tests for the strict curriculum validators."""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))

import validate_latex
import validate_lectures
import validate_notebooks
from verify_worked_examples import verify_black_scholes_example


def notebook(*, markdown: str, code: str, outputs: list[dict[str, object]]) -> dict[str, object]:
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {},
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": markdown},
            {
                "cell_type": "code",
                "execution_count": 1,
                "metadata": {},
                "outputs": outputs,
                "source": code,
            },
        ],
    }


def test_notebook_rejects_boilerplate_and_unsupported_math(tmp_path: Path) -> None:
    path = tmp_path / "bad.ipynb"
    path.write_text(
        json.dumps(
            notebook(
                markdown=(
                    "# Objective\nSynthetic example.\n"
                    "## Limitations\nTODO: replace this.\n"
                    r"\begin{equation}x=1\end{equation}"
                ),
                code="import quantxyz\nquantxyz.__name__",
                outputs=[{"output_type": "stream", "text": ["ok"]}],
            )
        ),
        encoding="utf-8",
    )
    errors = validate_notebooks.validate_notebook(path)
    assert any("boilerplate" in error for error in errors)
    assert any("unsupported math delimiter" in error for error in errors)


def test_notebook_rejects_empty_outputs_and_unused_quantxyz_import(tmp_path: Path) -> None:
    path = tmp_path / "bad.ipynb"
    path.write_text(
        json.dumps(
            notebook(
                markdown="# Objective\nSynthetic data.\n## Limitations\nNone.\n$x$",
                code="import quantxyz\nvalue = 1",
                outputs=[],
            )
        ),
        encoding="utf-8",
    )
    errors = validate_notebooks.validate_notebook(path)
    assert any("empty outputs" in error for error in errors)
    assert any("unused quantxyz import" in error for error in errors)


def test_stale_phase_paths_are_allowed_only_in_migration_or_archive() -> None:
    stale = "See docs/phase-01-foundations.md for the old material."
    assert validate_lectures.stale_phase_path_errors(Path("docs/index.md"), stale)
    assert not validate_lectures.stale_phase_path_errors(Path("docs/migration/map.md"), stale)
    assert not validate_lectures.stale_phase_path_errors(Path("archive/index.md"), stale)


def test_removed_learner_phase_path_families_are_rejected(tmp_path: Path) -> None:
    path = tmp_path / "README.md"
    path.write_text(
        "See docs/education/phase-01-foundations.md and governance/phase-gates.yaml.",
        encoding="utf-8",
    )
    matches = validate_lectures.LEGACY_ACTIVE_PATH_RE.findall(path.read_text(encoding="utf-8"))
    assert matches == [
        "docs/education/phase-01-foundations.md",
        "governance/phase-gates.yaml",
    ]


def test_canonical_black_scholes_example_has_parity_with_quantxyz() -> None:
    assert verify_black_scholes_example() == []


def test_markdown_math_validator_rejects_inline_display_and_unspaced_differential() -> None:
    source = r"The rule $$u_i=\int_a^b f(t),dt$$ is malformed."
    assert validate_latex._inline_markdown_display_errors(source)
    assert validate_latex._unspaced_math_differential_errors(source)
    assert "line 1" in validate_latex._unspaced_math_differential_errors(source)[0]
    assert validate_latex._unspaced_math_differential_errors(r"$g(x),dy$")
    assert validate_latex._unspaced_math_differential_errors(r"$g(x),dz$")
    assert not validate_latex._unspaced_math_differential_errors(r"$g(x)\,dy$")


def test_strict_markdown_math_contract_rejects_unsafe_delimiters() -> None:
    broken = "text $$x$$\n\\operatorname{Var}(X)\n\\(y\\)\n$z,dt$\n`$q$`"
    errors = validate_latex._strict_markdown_math_errors(broken)
    assert len(errors) >= 5
    assert any("blank line" in error for error in errors)
    assert any("operatorname" in error for error in errors)
    assert any("backticks" in error for error in errors)


def test_lecture_validator_rejects_template_math_and_missing_display_spacing() -> None:
    broken = "define\n$$\nx^2\n$$\nA training event uses " + chr(96) + "lim_{h→0}" + chr(96) + "."
    assert any(
        "opening requires" in error
        for error in validate_lectures.display_math_spacing_errors(broken)
    )
    assert any(
        "closing requires" in error
        for error in validate_lectures.display_math_spacing_errors(broken)
    )
    assert any("backticks" in error for error in validate_lectures._math_errors(broken))


def test_lecture_validator_requires_compiled_math_depth() -> None:
    assert validate_lectures._compiled_math_count("$x$ and $$y$$") == 2
