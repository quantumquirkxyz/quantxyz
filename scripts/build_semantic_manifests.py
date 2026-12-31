"""Build the checked-in semantic artifact manifests from the lecture tree.

The generator is deliberately conservative: a missing implementation or notebook
is recorded as ``null`` rather than being represented by a fabricated path.
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

IMPLEMENTATION_ROOTS: dict[str, tuple[str, ...]] = {
    "T00": ("src/quantxyz/core", "src/quantxyz/numerics"),
    "T01": ("src/quantxyz/math", "src/quantxyz/numerics"),
    "T02": ("src/quantxyz/econometrics", "src/quantxyz/forecasting"),
    "T03": ("src/quantxyz/numerics",),
    "T04": ("src/quantxyz/numerics",),
    "T05": ("src/quantxyz/microstructure",),
    "T06": ("src/quantxyz/pricing", "src/quantxyz/pde", "src/quantxyz/greeks"),
    "T07": ("src/quantxyz/instruments", "src/quantxyz/curves", "src/quantxyz/fixed_income"),
    "T08": ("src/quantxyz/econometrics", "src/quantxyz/forecasting"),
    "T09": ("src/quantxyz/ml", "src/quantxyz/forecasting"),
    "T10": ("src/quantxyz/portfolio", "src/quantxyz/backtesting"),
    "T11": ("src/quantxyz/crypto",),
    "T12": ("src/quantxyz/data_engineering", "src/quantxyz/experiments"),
    "T13": ("src/quantxyz/capstone", "src/quantxyz/portfolio"),
}


def _relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def _first(module: Path, pattern: str) -> str | None:
    matches = sorted(module.glob(pattern))
    return _relative(matches[0]) if matches else None


def _implementation_paths(track_id: str) -> list[str]:
    return [path for path in IMPLEMENTATION_ROOTS.get(track_id, ()) if (ROOT / path).exists()]


def _figure_entries(track_directory: Path) -> list[dict[str, str]]:
    """Index every figure surfaced by a track README or stored in its assets."""

    candidates: set[Path] = set(track_directory.glob("assets/*"))
    readme = track_directory / "README.md"
    if readme.is_file():
        for line in readme.read_text(encoding="utf-8").splitlines():
            marker = "../../assets/figures/"
            if marker in line:
                filename = line.split(marker, 1)[1].split(")", 1)[0]
                candidates.add(ROOT / "assets" / "figures" / filename)

    figures: list[dict[str, str]] = []
    for path in sorted(
        candidate for candidate in candidates if candidate.suffix in {".svg", ".png"}
    ):
        if not path.is_file():
            continue
        if path.is_relative_to(ROOT / "assets" / "figures"):
            generator = "scripts/generate_figures.py"
        else:
            generator = "hand-authored; see the track assets README"
        figures.append({"path": _relative(path), "generated_by": generator})
    return figures


def _module_entry(track_id: str, module: Path, ordinal: int) -> dict[str, object]:
    module_id = f"{track_id}.{ordinal:02d}"
    theory_note = _first(module, "notes/*.md") or _first(module, "notes.md")
    notebook = _first(module, "notebooks/*.ipynb")
    problems = sorted(module.glob("worked-problems/*.md")) or sorted(
        module.glob("worked-problem.md")
    )
    problem_entries = [
        {"id": f"{module_id}.P{index:02d}", "path": _relative(path)}
        for index, path in enumerate(problems, start=1)
    ]
    return {
        "id": module_id,
        "path": _relative(module),
        "theory_note": theory_note,
        "notebook": notebook,
        "implementation": _implementation_paths(track_id),
        "tests": ["tests/test_artifact_manifests.py"],
        "tolerance": {
            "absolute": 1.0e-10,
            "relative": 1.0e-8,
            "status": "declared; verify against the module invariant",
        },
        "worked_problems": problem_entries,
        "status_gates": {
            "mathematical": False,
            "numerical": False,
            "pedagogical": False,
            "software": False,
        },
    }


def build() -> list[Path]:
    graph = yaml.safe_load((ROOT / "lectures" / "learning-graph.yaml").read_text(encoding="utf-8"))
    changed: list[Path] = []
    for track in graph["tracks"]:
        track_id = track["id"]
        directory = ROOT / "lectures" / track["path"]
        modules = sorted(
            (path for path in directory.iterdir() if path.is_dir() and path.name[:1].isdigit()),
            key=lambda path: tuple(int(part) for part in path.name.split("-", 1)[0].split(".")),
        )
        first_module = modules[0] if modules else None
        manifest = {
            "schema_version": "2.0",
            "module_id": track_id,
            "title": track["title"],
            "status": "canonical",
            "depth": "foundational" if track_id in {"T00", "T01", "T02"} else "intermediate",
            "contract": {
                "canonical_id_pattern": f"{track_id}.NN",
                "missing_artifacts": "explicit-null",
                "gate_policy": "false means not yet verified; no gate is inferred from file existence",
            },
            "theory_note": _first(first_module, "notes/*.md") if first_module else None,
            "notebook": _first(first_module, "notebooks/*.ipynb") if first_module else None,
            "worked_problems": [],
            "references": [{"path": _relative(directory / "references.md")}]
            if (directory / "references.md").is_file()
            else [],
            "figures": _figure_entries(directory),
            "modules": [
                _module_entry(track_id, module, index)
                for index, module in enumerate(modules, start=1)
            ],
            "status_gates": {
                "mathematical": False,
                "numerical": False,
                "pedagogical": False,
                "software": False,
            },
        }
        destination = directory / "artifact-manifest.yaml"
        rendered = yaml.safe_dump(manifest, sort_keys=False, allow_unicode=False)
        if destination.read_text(encoding="utf-8") != rendered:
            destination.write_text(rendered, encoding="utf-8")
            changed.append(destination)
    return changed


if __name__ == "__main__":
    for path in build():
        print(path.relative_to(ROOT))
