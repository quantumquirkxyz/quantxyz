"""Validate the conceptual lecture-track contract.

This validator is deliberately source-only. It checks that theory notes and
notebooks declare the artifacts promised by ``lectures/README.md``; it does
not claim that a notebook ran successfully. Use ``tools/validate_notebooks.py
--execute`` for an actual headless execution attempt.
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
LECTURES = ROOT / "lectures"
REQUIRED_TRACKS = tuple(
    sorted(
        path.name
        for path in LECTURES.iterdir()
        if path.is_dir() and re.match(r"^\d{2}-", path.name)
    )
)
MATH_DELIMITER_RE = re.compile(r"\$\$|(?<!\$)\$(?!\$)|\\\(|\\\[")
UNSUPPORTED_MATH_DELIMITER_RE = re.compile(
    r"\\(?:begin|end)\{(?:equation\*?|align\*?|gather\*?|multline\*?|displaymath|math)\}"
)
BOILERPLATE_RE = re.compile(
    r"(?im)(?:^\s*(?:todo|tbd|fixme)\b|lorem ipsum|placeholder text|"
    r"replace (?:this|me)\b|your (?:text|answer|name) here|coming soon|"
    r"insert (?:text|content) here)"
)
STALE_PHASE_PATH_RE = re.compile(
    r"(?:\.\.?/|[A-Za-z0-9_.-]+/)(?:[A-Za-z0-9_.-]+/)*"
    r"phase[-_]\d{1,2}(?:[-_/][A-Za-z0-9_.-]+)*"
)
LEGACY_ACTIVE_PATH_RE = re.compile(
    r"(?:docs/(?:education|phases)/phase[-_]\d{1,2}(?:[-_/][A-Za-z0-9_.-]+)*"
    r"|docs/phase[-_]\d{1,2}(?:[-_/][A-Za-z0-9_.-]+)*"
    r"|curriculum/education/phase[-_]\d{1,2}(?:[-_/][A-Za-z0-9_.-]+)*"
    r"|governance/phase-gates\.yaml)"
)
FORBIDDEN_MATH_PATTERNS = (
    (re.compile(r"\\\(|\\\["), "non-GitHub math delimiters; use $...$ or $$...$$"),
    (re.compile(r"\\over\b"), "use \\frac{...}{...} instead of \\over"),
    (re.compile(r"\\sqrt\s+(?!\{)"), "use \\sqrt{...} with braces"),
    (re.compile(r"\bDelta_happrox\b"), "write \\Delta_h\\approx in math mode"),
    (re.compile(r"(?<!\\)\b(?:Delta|Gamma|Vega)="), "write the Greek with a LaTeX command"),
    (re.compile(r"\b(?:CBS|sigmaL|sigmaU)\("), "write the symbol using LaTeX math"),
    (re.compile(r"\be\^\([^)]*\btimes\b[^)]*\)"), "write exponentiation in LaTeX math"),
    (re.compile(r"\b(?:XT|ST)\b"), "write terminal variables as $X_T$ or $S_T$"),
    (re.compile(r"(?<!\\)\bmax\("), "write \\max in LaTeX math"),
    (re.compile(r"(?<!\\)\bln\("), "write \\ln in LaTeX math"),
    (re.compile(r"\(lesson lectures-"), "lesson-template boilerplate is forbidden"),
    (re.compile(r"(?im)^\s*\d+\.\s*Start with\s+"), "stub derivation template is forbidden"),
    (
        re.compile(r"\x60[^\x60]*(?:lim_|→|∂|∫|∑|α|β|σ|μ|λ)[^\x60]*\x60"),
        "mathematical expressions must use compiled LaTeX, not backticks",
    ),
)

# Wave 6 rejects generated audit prose and damaged tab-escape sequences.
FORBIDDEN_MATH_PATTERNS += (
    (
        re.compile(
            r"(?i)"
            + "Wave 5 "
            + "deepening: an auditable derivation"
            + r"|The quantity quantity represents|quantity = \\(7\\.0 - 2\\.0\\)"
        ),
        "generated historical boilerplate is not allowed",
    ),
    (
        re.compile(
            r"(?i)opSigma|(?<![A-Za-z])imes(?=[^A-Za-z]|$)|(?<![A-Za-z])heta(?=[^A-Za-z]|$)|(?<![A-Za-z])au(?=[^A-Za-z]|$)"
        ),
        "mangled LaTeX escape sequence",
    ),
)

# These strings are assembled so the validator does not trigger its own
# repository-wide artifact scan.  The scan is intentionally independent of
# ``git diff``: a leaked patch marker is bad even when it was committed.
PATCH_MARKER_PATTERNS = tuple(
    "".join(parts)
    for parts in (
        ("*** ", "Begin", " Patch"),
        ("*** ", "End", " Patch"),
        ("*** ", "Update", " File"),
        ("*** ", "Add", " File"),
        ("<" * 7,),
        (">" * 7,),
        ("=" * 7,),
    )
)
PATCH_MARKER_RE = re.compile("|".join(re.escape(marker) for marker in PATCH_MARKER_PATTERNS))
NOOP_LINE_RE = re.compile(
    r"^\s*(?:assert\s+(.+?)\s*==\s*\1|(?:value|result|output)\s*=\s*0\.0|assert\s+True)\s*$",
    re.IGNORECASE | re.MULTILINE,
)
DEPTH_FLOORS = {"note": 120, "worked-problem": 50, "latex": 100}
CONTENT_SUFFIXES = {".md", ".ipynb", ".py", ".tex"}
IMAGE_LINK_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
MERMAID_FENCE_RE = re.compile(r"^\s*(```|~~~)mermaid\s*$", re.MULTILINE)


def tracked_repository_files() -> tuple[Path, ...]:
    """Return existing tracked text candidates, excluding generated caches."""
    try:
        output = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"], text=False)
        names = output.decode("utf-8").split("\0")
    except (OSError, subprocess.CalledProcessError):
        names = [str(path.relative_to(ROOT)) for path in ROOT.rglob("*") if path.is_file()]
    return tuple(
        ROOT / name
        for name in names
        if name and (ROOT / name).is_file() and (ROOT / name).suffix.lower() in CONTENT_SUFFIXES
    )


def substantive_line_count(text: str) -> int:
    """Count content lines while ignoring blank lines and fenced delimiters."""
    return sum(
        bool(line.strip()) and not line.strip().startswith("```") for line in text.splitlines()
    )


def _normalise_sentence(sentence: str) -> str:
    return " ".join(re.findall(r"[a-z0-9']+", sentence.lower()))


def _notebook_markdown(text: str) -> str:
    try:
        document = json.loads(text)
    except json.JSONDecodeError:
        return text
    return "\n".join(
        cell_source(cell)
        for cell in document.get("cells", [])
        if isinstance(cell, dict) and cell.get("cell_type") == "markdown"
    )


def _ast_integrity_errors(source: str, path: Path) -> list[str]:
    """Detect assertions that can pass without checking a computed result."""
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    errors: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            test = node.test
            if isinstance(test, ast.Constant) and test.value is True:
                errors.append(f"{path}: no-op assertion `assert True` at line {node.lineno}")
            elif (
                isinstance(test, ast.Compare)
                and len(test.ops) == 1
                and isinstance(test.ops[0], ast.Eq)
            ):
                left = ast.dump(test.left, include_attributes=False)
                right = ast.dump(test.comparators[0], include_attributes=False)
                if left == right:
                    errors.append(f"{path}: tautological assertion at line {node.lineno}")
                elif (
                    isinstance(test.comparators[0], ast.Call)
                    and isinstance(test.comparators[0].func, ast.Attribute)
                    and test.comparators[0].func.attr == "approx"
                    and test.comparators[0].args
                    and ast.dump(test.left, include_attributes=False)
                    == ast.dump(test.comparators[0].args[0], include_attributes=False)
                ):
                    errors.append(
                        f"{path}: self-comparison through pytest.approx at line {node.lineno}"
                    )
        if (
            isinstance(node, ast.Assign)
            and any(
                isinstance(target, ast.Name) and target.id in {"value", "result", "output"}
                for target in node.targets
            )
            and isinstance(node.value, ast.Constant)
            and node.value.value == 0.0
        ):
            errors.append(f"{path}: placeholder zero assignment at line {node.lineno}")
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith(
            "test_"
        ):
            meaningful = [
                item
                for item in node.body
                if not isinstance(item, ast.Expr)
                or not isinstance(item.value, ast.Constant)
                or item.value.value != "docstring"
            ]
            if meaningful and all(
                isinstance(item, (ast.Pass, ast.Expr))
                and not (isinstance(item, ast.Expr) and isinstance(item.value, ast.Call))
                for item in meaningful
            ):
                errors.append(
                    f"{path}: pass-only test function `{node.name}` at line {node.lineno}"
                )
    return errors


def _content_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return _notebook_markdown(text) if path.suffix == ".ipynb" else text


def repository_integrity_report() -> dict[str, object]:
    """Run the Wave 5 integrity scan once and return machine-readable facts."""
    files = tracked_repository_files()
    marker_hits: list[str] = []
    noop_hits: list[str] = []
    sentence_files: dict[str, set[str]] = defaultdict(set)
    for path in files:
        text = path.read_text(encoding="utf-8")
        if PATCH_MARKER_RE.search(text):
            marker_hits.append(str(path.relative_to(ROOT)))
        text_for_ast = text
        if path.suffix == ".ipynb":
            try:
                document = json.loads(text)
                text_for_ast = "\n".join(
                    cell_source(cell)
                    for cell in document.get("cells", [])
                    if isinstance(cell, dict) and cell.get("cell_type") == "code"
                )
            except json.JSONDecodeError:
                pass
        if NOOP_LINE_RE.search(text) or _ast_integrity_errors(text_for_ast, path):
            noop_hits.append(str(path.relative_to(ROOT)))
        if (
            any(part in {"notes", "worked-problems", "notebooks"} for part in path.parts)
            or path.suffix == ".ipynb"
        ):
            markdown = _content_text(path)
            for sentence in re.split(r"(?<=[.!?])\s+", markdown):
                normalized = _normalise_sentence(sentence)
                if len(normalized.split()) >= 8:
                    sentence_files[normalized].add(str(path.relative_to(ROOT)))
    repeated = {
        sentence: sorted(paths) for sentence, paths in sentence_files.items() if len(paths) >= 3
    }
    return {
        "files_scanned": len(files),
        "patch_marker_files": sorted(set(marker_hits)),
        "patch_marker_occurrences": sum(
            len(PATCH_MARKER_RE.findall(path.read_text(encoding="utf-8"))) for path in files
        ),
        "noop_files": sorted(set(noop_hits)),
        "noop_occurrences": sum(
            len(NOOP_LINE_RE.findall(path.read_text(encoding="utf-8"))) for path in files
        ),
        "repeated_boilerplate_sentences": repeated,
        "repeated_boilerplate_count": len(repeated),
        "repeated_boilerplate_files": sorted(
            {path for paths in repeated.values() for path in paths}
        ),
    }


def repository_integrity_errors() -> list[str]:
    report = repository_integrity_report()
    errors: list[str] = []
    if report["patch_marker_files"]:
        errors.append(
            f"patch/conflict markers found in {len(report['patch_marker_files'])} tracked files"
        )
    if report["noop_files"]:
        errors.append(
            "no-op assertions or placeholder zero assignments found in "
            f"{len(report['noop_files'])} tracked files"
        )
    return errors


def _depth_error(path: Path, kind: str) -> str | None:
    count = substantive_line_count(path.read_text(encoding="utf-8"))
    floor = DEPTH_FLOORS[kind]
    return None if count >= floor else f"substantive depth {count} < required {floor} lines"


def cell_source(cell: dict[str, object]) -> str:
    value = cell.get("source", [])
    return "".join(value) if isinstance(value, list) else str(value)


def _math_errors(text: str) -> list[str]:
    errors = [message for pattern, message in FORBIDDEN_MATH_PATTERNS if pattern.search(text)]
    if UNSUPPORTED_MATH_DELIMITER_RE.search(text):
        errors.append("unsupported math delimiter; use only $, $$, \\( ... \\), or \\[ ... \\]")
    if text.count("\\(") != text.count("\\)"):
        errors.append("unbalanced \\( ... \\) math delimiters")
    if text.count("\\[") != text.count("\\]"):
        errors.append("unbalanced \\[ ... \\] math delimiters")
    if len(re.findall(r"(?<!\\)\$\$", text)) % 2:
        errors.append("unbalanced $$ ... $$ math delimiters")
    single_dollars = re.sub(r"(?<!\\)\$\$", "", text)
    if len(re.findall(r"(?<!\\)\$", single_dollars)) % 2:
        errors.append("unbalanced $ ... $ math delimiters")
    return errors


def inline_display_math_errors(text: str) -> list[str]:
    """Reject display delimiters embedded in prose or table cells.

    GitHub renders ``$$`` as a display block only when the delimiters occupy
    their own lines.  A single-line block is accepted when the entire line is
    the display expression; prose must use single-dollar inline math instead.
    """
    errors: list[str] = []
    for number, line in enumerate(text.splitlines(), start=1):
        if "$$" not in line:
            continue
        stripped = line.strip()
        if stripped == "$$":
            continue
        if stripped.startswith("$$") and stripped.endswith("$$"):
            continue
        errors.append(f"inline $$ display math in prose at line {number}")
    return errors


def display_math_spacing_errors(text: str) -> list[str]:
    """Require blank lines immediately around every standalone display block."""
    errors: list[str] = []
    lines = text.splitlines()
    openings = [index for index, line in enumerate(lines) if line.strip() == "$$"]
    for index in openings:
        if index and lines[index - 1].strip():
            errors.append(f"display $$ opening requires a blank line at line {index + 1}")
    for opening in openings:
        closing = next(
            (i for i in range(opening + 1, len(lines)) if lines[i].strip() == "$$"), None
        )
        if closing is not None and closing + 1 < len(lines) and lines[closing + 1].strip():
            errors.append(f"display $$ closing requires a blank line at line {closing + 1}")
    return errors


def _compiled_math_count(text: str) -> int:
    display = len(re.findall(r"(?<!\\)\$\$(.*?)\$\$", text, re.DOTALL))
    inline = len(re.findall(r"(?<!\$)\$(?!\$).*?(?<!\$)\$(?!\$)", text))
    return display + inline


def _boilerplate_errors(text: str) -> list[str]:
    if BOILERPLATE_RE.search(text):
        return ["boilerplate or placeholder text is not allowed"]
    normalized: dict[str, int] = defaultdict(int)
    for line in text.splitlines():
        candidate = re.sub(r"\d+", "#", line.strip())
        if len(candidate) >= 40:
            normalized[candidate] += 1
    if any(count >= 4 for count in normalized.values()):
        return ["repeated numbered template lines are not allowed"]
    return []


def _unused_quantxyz_imports(source: str) -> list[str]:
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return []
    imported: dict[str, str] = {}
    for node in tree.body:
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "quantxyz" or alias.name.startswith("quantxyz."):
                    imported[alias.asname or alias.name.split(".")[0]] = alias.name
        elif (
            isinstance(node, ast.ImportFrom) and node.module and node.module.startswith("quantxyz")
        ):
            for alias in node.names:
                if alias.name == "*":
                    continue
                imported[alias.asname or alias.name] = f"{node.module}.{alias.name}"
    used = {
        node.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)
    }
    return [name for name in imported if name not in used]


def _executed_cell_output_error(cell: dict[str, object]) -> str | None:
    count = cell.get("execution_count")
    if count is None:
        return None
    outputs = cell.get("outputs")
    if not isinstance(outputs, list) or not outputs:
        return "executed code cell has empty outputs"
    for output in outputs:
        if not isinstance(output, dict):
            continue
        output_type = output.get("output_type")
        if output_type == "stream" and output.get("text"):
            return None
        if output_type in {"execute_result", "display_data"} and output.get("data"):
            return None
        if output_type == "error":
            return "executed code cell contains an error output"
    return "executed code cell has empty outputs"


def stale_phase_path_errors(path: Path, text: str) -> list[str]:
    if any(part.lower() in {"migration", "archive"} for part in path.parts):
        return []
    matches = sorted(set(STALE_PHASE_PATH_RE.findall(text)))
    if not matches:
        return []
    return ["stale phase path outside migration/archive: " + ", ".join(matches)]


def validate_active_repository_paths() -> list[str]:
    """Reject references to removed learner-facing phase paths.

    Operational compatibility paths remain valid when they exist. Historical
    references are allowed only in the archive and migration records, where
    they are part of the documented provenance map.
    """

    roots = (ROOT / "README.md", ROOT / "docs", ROOT / "curriculum", ROOT / "governance")
    suffixes = {".md", ".yaml", ".yml", ".json", ".py", ".tex"}
    failures: list[str] = []
    paths: list[Path] = []
    for root in roots:
        if root.is_file():
            paths.append(root)
        elif root.is_dir():
            paths.extend(
                path for path in root.rglob("*") if path.is_file() and path.suffix in suffixes
            )
    for path in paths:
        if any(part.lower() in {"migration", "archive"} for part in path.parts):
            continue
        matches = sorted(set(LEGACY_ACTIVE_PATH_RE.findall(path.read_text(encoding="utf-8"))))
        if matches:
            failures.append(
                f"{path.relative_to(ROOT)}: removed learner-facing phase path: "
                + ", ".join(matches)
            )
    return failures


def validate_markdown_images() -> list[str]:
    """Ensure local Markdown image references resolve to non-empty artifacts."""
    failures: list[str] = []
    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for raw_target in IMAGE_LINK_RE.findall(text):
            target = unquote(raw_target.strip("<>"))
            parsed = urlparse(target)
            if parsed.scheme or parsed.netloc or target.startswith("#"):
                continue
            candidate = (path.parent / parsed.path).resolve()
            if not candidate.is_file():
                failures.append(f"{path.relative_to(ROOT)}: missing image {target}")
            elif candidate.stat().st_size == 0:
                failures.append(f"{path.relative_to(ROOT)}: empty image {target}")
    return failures


def validate_mermaid_blocks() -> list[str]:
    """Check Mermaid fence pairing and the required diagram declaration line."""
    failures: list[str] = []
    for path in ROOT.rglob("*.md"):
        lines = path.read_text(encoding="utf-8").splitlines()
        index = 0
        while index < len(lines):
            if not re.match(r"^\s*(?:```|~~~)mermaid\s*$", lines[index]):
                index += 1
                continue
            opener = lines[index].strip()[:3]
            index += 1
            body: list[str] = []
            while index < len(lines) and lines[index].strip() != opener:
                body.append(lines[index])
                index += 1
            if index == len(lines):
                failures.append(f"{path.relative_to(ROOT)}: unclosed Mermaid fence")
                break
            declaration = next((line.strip() for line in body if line.strip()), "")
            if not re.match(
                r"^(flowchart|graph|sequenceDiagram|stateDiagram|classDiagram)\b", declaration
            ):
                failures.append(
                    f"{path.relative_to(ROOT)}: Mermaid block has no diagram declaration"
                )
            index += 1
    return failures


def validate_decimal_structure() -> list[str]:
    """Ensure every decimal sub-track prefix has exactly one directory."""
    failures: list[str] = []
    for track in REQUIRED_TRACKS:
        directory = LECTURES / track
        prefixes: dict[str, list[str]] = {}
        for child in directory.iterdir() if directory.is_dir() else ():
            if not child.is_dir():
                continue
            match = re.match(r"^(\d+\.\d+)-", child.name)
            if match:
                prefixes.setdefault(match.group(1), []).append(child.name)
        for prefix, names in prefixes.items():
            if len(names) > 1:
                failures.append(
                    f"{track}: duplicate decimal prefix {prefix}: {', '.join(sorted(names))}"
                )
    stale_headers = {
        "08-econometrics-and-time-series": "Track 06",
        "10-portfolio-risk-and-backtesting": "Track 07",
        "12-data-and-research-engineering": "Track 08",
    }
    for track, stale in stale_headers.items():
        readme = LECTURES / track / "README.md"
        if readme.is_file() and stale in readme.read_text(encoding="utf-8"):
            failures.append(f"{readme.relative_to(ROOT)}: stale heading {stale}")
    for track in REQUIRED_TRACKS:
        directory = LECTURES / track
        readme = directory / "README.md"
        if not readme.is_file():
            failures.append(f"{track}: missing domain README")
            continue
        readme_text = readme.read_text(encoding="utf-8")
        for child in directory.iterdir():
            if (
                child.is_dir()
                and re.match(r"^\d+\.\d+-", child.name)
                and child.name not in readme_text
            ):
                failures.append(
                    f"{readme.relative_to(ROOT)}: missing sub-track link for {child.name}"
                )
    return failures


def validate_theory(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    rebuilt_foundations = "01-mathematical-foundations" in path.parts and any(
        part[:2].isdigit() and part[1] == "." for part in path.parts
    )
    errors = (
        (_math_errors(text) if rebuilt_foundations else [])
        + inline_display_math_errors(text)
        + (display_math_spacing_errors(text) if rebuilt_foundations else [])
        + (_boilerplate_errors(text) if rebuilt_foundations else [])
        + stale_phase_path_errors(path, text)
    )
    if path.parent.name == "notes":
        depth_error = _depth_error(path, "note")
        if depth_error:
            errors.append(depth_error)
        if rebuilt_foundations and _compiled_math_count(text) < 8:
            errors.append(
                "mathematical-foundations note requires at least 8 compiled LaTeX expressions"
            )
    if not MATH_DELIMITER_RE.search(text):
        errors.append("theory note must contain delimited LaTeX math")
    lowered = text.lower()
    if "assumption" not in lowered and "assume" not in lowered:
        errors.append("theory note must state assumptions")
    if "06-derivatives-and-volatility" in path.parts:
        required_values = ("0.636831", "0.559618", "10.450584", "5.573526")
        missing = [value for value in required_values if value not in text]
        if missing:
            errors.append(
                "Black–Scholes example is incomplete; missing values: " + ", ".join(missing)
            )
        if "parity" not in lowered or "5.573526" not in text:
            errors.append("worked example must numerically verify put-call parity")
        if re.search(
            r"evaluate\s+N\([^\n]+\).*substitute\s*\.?$", text, re.IGNORECASE | re.MULTILINE
        ):
            errors.append(
                "worked example stops at evaluation instructions instead of final numbers"
            )
    return errors


def validate_notebook(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"cannot read notebook JSON: {exc}"]
    if document.get("nbformat") != 4:
        errors.append("notebook must use nbformat 4")
    cells = document.get("cells", [])
    if not isinstance(cells, list):
        return errors + ["cells must be a list"]
    markdown = "\n".join(
        cell_source(cell)
        for cell in cells
        if isinstance(cell, dict) and cell.get("cell_type") == "markdown"
    )
    rebuilt_foundations = "01-mathematical-foundations" in path.parts and any(
        part[:2].isdigit() and part[1] == "." for part in path.parts
    )
    if rebuilt_foundations:
        errors.extend(_math_errors(markdown))
    errors.extend(inline_display_math_errors(markdown))
    errors.extend(_boilerplate_errors(markdown))
    errors.extend(stale_phase_path_errors(path, markdown))
    code_cells = [
        cell for cell in cells if isinstance(cell, dict) and cell.get("cell_type") == "code"
    ]
    lowered = markdown.lower()
    for marker in ("objective", "limitations", "synthetic"):
        if marker not in lowered:
            errors.append(f"missing markdown marker: {marker}")
    if not code_cells:
        errors.append("notebook must contain code cells")
    if rebuilt_foundations and not MATH_DELIMITER_RE.search(markdown):
        errors.append("notebook Markdown must contain delimited LaTeX math")
    combined_code = "\n".join(cell_source(cell) for cell in code_cells)
    for name in _unused_quantxyz_imports(combined_code):
        errors.append(f"unused quantxyz import: {name}")
    for index, cell in enumerate(code_cells, start=1):
        output_error = _executed_cell_output_error(cell)
        if output_error:
            errors.append(f"code cell {index}: {output_error}")
    if rebuilt_foundations and not any(
        token in combined_code for token in ("matplotlib", "plt.", "plot(", "hist(", "bar(")
    ):
        errors.append("notebook must contain a visualization")
    if not re.search(r"\bassert\b", combined_code):
        errors.append("notebook must contain an assertion")
    for index, cell in enumerate(code_cells, start=1):
        source = cell_source(cell)
        try:
            ast.parse(source)
        except SyntaxError as exc:
            errors.append(f"code cell {index} has invalid Python: {exc}")
        if re.search(r";\s*\S", source):
            errors.append(f"code cell {index} uses semicolon-packed statements")
    if path.is_relative_to(LECTURES) and not re.search(
        r"(?:from|import)\s+quantxyz(?:\.|\s|$)", combined_code
    ):
        errors.append("canonical lecture notebook must import implementation code from quantxyz")
    if path.name.startswith("derivatives") and re.search(
        r"^def\s+(?:N|bs)\s*\(", combined_code, re.MULTILINE
    ):
        errors.append("derivatives notebook re-implements pricing functions inline")
    return errors


def main() -> int:
    failures: dict[str, list[str]] = {}
    integrity_errors = repository_integrity_errors()
    if integrity_errors:
        failures["repository-integrity"] = integrity_errors
    repository_path_errors = validate_active_repository_paths()
    if repository_path_errors:
        failures["repository-paths"] = repository_path_errors
    structure_errors = validate_decimal_structure()
    if structure_errors:
        failures["decimal-structure"] = structure_errors
    image_errors = validate_markdown_images()
    if image_errors:
        failures["markdown-images"] = image_errors
    mermaid_errors = validate_mermaid_blocks()
    if mermaid_errors:
        failures["mermaid"] = mermaid_errors
    for track in REQUIRED_TRACKS:
        directory = LECTURES / track
        if not directory.is_dir():
            failures[track] = ["track directory is missing"]
            continue
        errors: list[str] = []
        for required in ("README.md", "references.md"):
            if not (directory / required).is_file():
                errors.append(f"{required} is missing")
        theory = sorted(directory.glob("notes/**/*.md"))
        root_theory = directory / "theory.md"
        if root_theory.is_file():
            theory.append(root_theory)
        notebooks = sorted(directory.rglob("*.ipynb"))
        if not theory:
            errors.append("no theory Markdown file found")
        if not notebooks:
            errors.append("no practical notebook found")
        for note in theory:
            errors.extend(
                f"{note.relative_to(directory)}: {error}" for error in validate_theory(note)
            )
        worked = sorted(
            set(directory.glob("worked-problem.md"))
            | set(directory.glob("worked-problems/**/*.md"))
        )
        for problem in worked:
            depth_error = _depth_error(problem, "worked-problem")
            if depth_error:
                errors.append(f"{problem.relative_to(directory)}: {depth_error}")
        for notebook in notebooks:
            errors.extend(
                f"{notebook.relative_to(directory)}: {error}"
                for error in validate_notebook(notebook)
            )
        if errors:
            failures[track] = errors
    if failures:
        for track, errors in failures.items():
            print(track + ":")
            for error in errors:
                print("  - " + error)
        return 1
    print(f"validated {len(REQUIRED_TRACKS)} conceptual lecture tracks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
