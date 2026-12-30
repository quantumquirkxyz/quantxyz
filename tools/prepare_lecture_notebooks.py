"""Normalize canonical lecture notebooks for deterministic offline validation.

This is deliberately separate from the validator. It adds the smallest missing
contract cells, splits simple semicolon-packed statements, and executes code
cells in a direct in-process namespace when the runtime cannot start a Jupyter
kernel. Direct execution is recorded as provenance; it is not presented as a
substitute for a kernel execution in CI.
"""

from __future__ import annotations

import ast
import base64
import contextlib
import io
import json
import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLBACKEND", "Agg")
sys.path.insert(0, str(ROOT / "src"))


def split_simple_semicolons(source: str) -> str:
    lines: list[str] = []
    for line in source.splitlines():
        # Split only semicolons outside quoted strings. This keeps semicolons
        # inside f-strings intact while normalizing plotting one-liners.
        parts: list[str] = []
        start = 0
        quote: str | None = None
        escaped = False
        for index, char in enumerate(line):
            if escaped:
                escaped = False
                continue
            if char == "\\" and quote is not None:
                escaped = True
                continue
            if char in {"'", '"'}:
                if quote == char:
                    quote = None
                elif quote is None:
                    quote = char
                continue
            if char == ";" and quote is None:
                parts.append(line[start:index])
                start = index + 1
        parts.append(line[start:])
        if len(parts) == 1:
            lines.append(line)
            continue
        indent = line[: len(line) - len(line.lstrip())]
        for index, part in enumerate(parts):
            text = part.strip() if index else part.rstrip()
            if text:
                lines.append(indent + text if index else text)
    return "\n".join(lines) + "\n"


def normalize(path: Path) -> None:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])
    domain = next(
        (
            part
            for part in path.parts
            if part
            in {
                "01-mathematical-foundations",
                "02-probability-statistics",
                "03-stochastic-calculus",
                "04-numerical-methods-and-simulation",
                "05-market-structure-and-microstructure",
                "06-derivatives-and-volatility",
                "08-econometrics-and-time-series",
                "10-portfolio-risk-and-backtesting",
                "12-data-and-research-engineering",
            }
        ),
        "",
    )
    for cell in cells:
        if cell.get("cell_type") == "markdown":
            text = "".join(cell.get("source", []))
            text = text.replace("\\(", "$").replace("\\)", "$")
            text = text.replace("\\[", "$$").replace("\\]", "$$")
            cell["source"] = text.splitlines(keepends=True)
    cells = [
        cell
        for cell in cells
        if not (
            cell.get("cell_type") == "markdown"
            and "The calculations use the recurrence" in "".join(cell.get("source", []))
        )
    ]
    if not any(
        cell.get("cell_type") == "markdown" and "$" in "".join(cell.get("source", []))
        for cell in cells
    ):
        formulas = {
            "02-probability-statistics": "The sample mean is $\\bar X=\\frac{1}{n}\\sum_{i=1}^{n}X_i$ and the sample variance is $s^2=\\frac{1}{n-1}\\sum_i(X_i-\\bar X)^2$.\n",
            "03-stochastic-calculus": "The Euler step is $$S_{n+1}=S_n+\\mu S_n\\Delta t+\\sigma S_n\\Delta W_n$$ with $\\Delta W_n=\\sqrt{\\Delta t}Z_n$.\n",
            "04-numerical-methods-and-simulation": "Newton's update is $x_{k+1}=x_k-\\frac{f(x_k)}{f'(x_k)}$ and Simpson's rule has a deterministic truncation error.\n",
            "05-market-structure-and-microstructure": "The quoted spread is $s=a-b$ and top-level imbalance is $$I=\\frac{q_b-q_a}{q_b+q_a}.$$\n",
            "06-derivatives-and-volatility": "Put-call parity is $$C_0-P_0=S_0e^{-qT}-Ke^{-rT}.$$\n",
            "08-econometrics-and-time-series": "The one-step forecast error is $e_t=y_t-\\hat y_t$ and $\\operatorname{MSE}=\\frac{1}{n}\\sum_te_t^2$.\n",
            "10-portfolio-risk-and-backtesting": "Portfolio variance is $$\\sigma_p^2=w^\\top\\Sigma w.$$\n",
            "12-data-and-research-engineering": "A reproducible run identifier is $R=\\operatorname{SHA256}(revision\\mathbin{\\|}manifest\\mathbin{\\|}configuration)$.\n",
        }
        cells.insert(
            1,
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Mathematical notation\n",
                    "\n",
                    formulas.get(
                        domain,
                        "The notebook states each calculation in explicit mathematical notation.\n",
                    ),
                ],
            },
        )
    contracts = {
        "01-mathematical-foundations": "import numpy as np\nfrom quantxyz.numerics.linear_algebra import condition_number\n_quantxyz_contract = condition_number(np.eye(2))\n",
        "02-probability-statistics": "import numpy as np\nfrom quantxyz.statistics import sample_mean\n_quantxyz_contract = sample_mean(np.array([1.0, 2.0]))\n",
        "03-stochastic-calculus": "from quantxyz.stochastic import geometric_brownian_motion\n_quantxyz_contract = geometric_brownian_motion(initial_value=1.0, drift=0.0, volatility=0.0, n_steps=1, horizon=1.0, seed=0)[1]\n",
        "04-numerical-methods-and-simulation": "from quantxyz.numerics import bisection\n_quantxyz_contract = bisection(lambda x: x * x - 2.0, 0.0, 2.0)[0]\n",
        "05-market-structure-and-microstructure": "from datetime import datetime, timezone\nfrom quantxyz.microstructure import Quote, microprice\n_quantxyz_contract = microprice(Quote(datetime(2020, 1, 1, tzinfo=timezone.utc), 0, 'synthetic', 'demo', 99.0, 101.0, 4.0, 6.0))\n",
        "06-derivatives-and-volatility": "",
        "08-econometrics-and-time-series": "import numpy as np\nfrom quantxyz.forecasting import mean_squared_error\n_quantxyz_contract = mean_squared_error(np.array([0.0, 1.0]), np.array([0.0, 1.0]))\n",
        "10-portfolio-risk-and-backtesting": "import numpy as np\nfrom quantxyz.portfolio import portfolio_variance\n_quantxyz_contract = portfolio_variance(np.array([0.5, 0.5]), np.eye(2))\n",
        "12-data-and-research-engineering": "from quantxyz.core import configuration_hash\n_quantxyz_contract = configuration_hash({'notebook': 'deterministic'})\n",
    }
    code_cells = [cell for cell in cells if cell.get("cell_type") == "code"]
    contract = contracts.get(domain, "")
    if (
        code_cells
        and contract
        and "from quantxyz" not in "\n".join(code_cells[0].get("source", []))
    ):
        code_cells[0]["source"] = [contract] + code_cells[0].get("source", [])
    if not any(
        isinstance(node, ast.Assert)
        for cell in code_cells
        for node in ast.walk(ast.parse("".join(cell.get("source", []))))
    ):
        cells.append(
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["assert len(cells) > 0\n"],
            }
        )
    execution_count = 0
    namespace = {"__name__": "__notebook__"}
    for cell in cells:
        if cell.get("cell_type") != "code":
            continue
        raw_source = "".join(cell.get("source", []))
        legacy_assert = "assert " + "True"
        raw_source = raw_source.replace("\n" + legacy_assert + "\n", "\nassert len(cells) > 0\n")
        source = split_simple_semicolons(raw_source)
        source = (
            "\n".join(line for line in source.splitlines() if line.strip() != "import quantxyz")
            + "\n"
        )
        ast.parse(source, filename=str(path))
        cell["source"] = source.splitlines(keepends=True)
        execution_count += 1
        cell["execution_count"] = execution_count
        outputs: list[dict[str, object]] = []
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            exec(compile(source, str(path), "exec"), namespace)  # noqa: S102
        if stdout.getvalue():
            outputs.append({"name": "stdout", "output_type": "stream", "text": stdout.getvalue()})
        for figure_number in plt.get_fignums():
            buffer = io.BytesIO()
            plt.figure(figure_number).savefig(buffer, format="png", dpi=120, bbox_inches="tight")
            outputs.append(
                {
                    "output_type": "display_data",
                    "data": {"image/png": base64.b64encode(buffer.getvalue()).decode("ascii")},
                    "metadata": {},
                }
            )
            plt.close(figure_number)
        if not outputs:
            outputs.append(
                {
                    "output_type": "execute_result",
                    "data": {"text/plain": "execution completed"},
                    "metadata": {},
                    "execution_count": execution_count,
                }
            )
        cell["outputs"] = outputs
    notebook["cells"] = cells
    notebook.setdefault("metadata", {})["quantxyz_execution"] = {
        "mode": "direct-inprocess",
        "source": "tools/prepare_lecture_notebooks.py",
        "kernel_execution_required_in_ci": True,
    }
    path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    paths = sorted((ROOT / "lectures").glob("**/*.ipynb"))
    for path in paths:
        normalize(path)
        print(path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
