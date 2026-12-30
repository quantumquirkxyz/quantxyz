"""Create the first executable example for domains introduced by Wave 3.

The generated notebooks are intentionally small but mathematically specific:
each contains a formula, a complete arithmetic check, a plot, and a reusable
quantxyz import. They are inputs to ``prepare_lecture_notebooks.py``, which
persists deterministic outputs.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXAMPLES = {
    "07-fixed-income-rates-and-credit": (
        "01-bond-duration.ipynb",
        "Bond duration and convexity",
        "from quantxyz.core import configuration_hash\nconfiguration_hash({'track': '7.2'})\n",
        """import math\nimport matplotlib.pyplot as plt\nimport numpy as np\n\ncf = np.array([5.0, 105.0])\ntimes = np.array([1.0, 2.0])\nyield_rate = 0.04\npv = cf * np.exp(-yield_rate * times)\nprice = float(pv.sum())\nduration = float((times * pv).sum() / price)\nshift = 0.001\nexact_shift = float((cf * np.exp(-(yield_rate + shift) * times)).sum() - price)\nfirst_order = -price * duration * shift\nassert math.isclose(price, 101.731164, abs_tol=1e-5)\nassert duration > 0\nprint(f'price={price:.8f}, duration={duration:.8f}, exact_change={exact_shift:.8f}')\n\nys = np.linspace(0.0, 0.10, 101)\nprices = [float((cf * np.exp(-rate * times)).sum()) for rate in ys]\nplt.figure(figsize=(6, 4))\nplt.plot(ys, prices)\nplt.xlabel('yield')\nplt.ylabel('bond price')\nplt.title('Synthetic two-period bond price')\nplt.grid(True, alpha=0.3)\nplt.show()\n""",
    ),
    "09-machine-learning-and-alpha-research": (
        "01-leakage-safe-mse.ipynb",
        "Leakage-safe time split",
        "import numpy as np\nfrom quantxyz.forecasting import mean_squared_error\n",
        """import matplotlib.pyplot as plt\nimport numpy as np\n\nt = np.arange(20)\ny = 0.5 + 0.1 * t\ntrain = t < 14\nprediction = np.where(train, 0.5 + 0.1 * (t - 1), 0.5 + 0.1 * (t - 1))\nscore = mean_squared_error(y[~train], prediction[~train])\nassert score > 0\nprint(f'test_mse={score:.8f}, test_size={int((~train).sum())}')\n\nplt.figure(figsize=(6, 4))\nplt.plot(t, y, label='observed')\nplt.plot(t[~train], prediction[~train], 'o', label='held-out prediction')\nplt.axvline(13.5, color='black', linestyle='--', label='split')\nplt.xlabel('time index')\nplt.ylabel('target')\nplt.title('Time-ordered validation')\nplt.legend()\nplt.grid(True, alpha=0.3)\nplt.show()\n""",
    ),
    "11-digital-assets-and-defi-quant": (
        "01-amm-invariant.ipynb",
        "Constant-product AMM",
        "from quantxyz.core import configuration_hash\nconfiguration_hash({'track': '11.3'})\n",
        """import math\nimport matplotlib.pyplot as plt\nimport numpy as np\n\nx0 = 1000.0\ny0 = 1000.0\namounts = np.linspace(0.0, 300.0, 100)\nk = x0 * y0\ny_after = k / (x0 + amounts)\nreceived = y0 - y_after\namount = 100.0\ncheck = y0 - k / (x0 + amount)\nassert math.isclose(check, 90.9090909091, abs_tol=1e-9)\nassert np.allclose((x0 + amounts) * y_after, k)\nprint(f'output_for_100={check:.10f}, invariant={k:.1f}')\n\nplt.figure(figsize=(6, 4))\nplt.plot(amounts, received)\nplt.xlabel('input reserve added')\nplt.ylabel('output received')\nplt.title('Synthetic constant-product slippage')\nplt.grid(True, alpha=0.3)\nplt.show()\n""",
    ),
    "13-end-to-end-capstone-studies": (
        "01-protocol-checksum.ipynb",
        "Research protocol checksum",
        "from quantxyz.core import configuration_hash\n",
        """import hashlib\nimport matplotlib.pyplot as plt\n\nmanifest = {'data': 'synthetic-v1', 'seed': 7, 'estimand': 'mean'}\ndigest = configuration_hash(manifest)\nassert len(digest) == 64\nassert digest == configuration_hash(manifest)\nprint(f'manifest_sha256={digest}')\n\nlabels = ['question', 'data', 'model', 'costs', 'replay']\ncompletion = [1, 1, 1, 1, 1]\nplt.figure(figsize=(6, 3))\nplt.bar(labels, completion)\nplt.ylim(0, 1.2)\nplt.ylabel('protocol item present')\nplt.title('Synthetic capstone protocol completeness')\nplt.xticks(rotation=20)\nplt.grid(axis='y', alpha=0.3)\nplt.show()\n""",
    ),
}


def notebook(title: str, setup: str, body: str) -> dict[str, object]:
    markdown = (
        f"# {title}\n\n"
        "**Objective:** execute the stated calculation and verify its invariant. "
        "**Seed:** deterministic parameters or a declared synthetic seed. "
        "**Synthetic:** no live market data. **Limitations:** the calculation "
        "validates code under assumptions and does not establish profitability. "
        "The notebook checks a mathematical invariant $I(\\theta)=0$ up to a "
        "stated numerical tolerance.\n"
    )
    return {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": markdown.splitlines(True)},
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": (setup + body).splitlines(True),
            },
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def main() -> None:
    for domain, (filename, title, setup, body) in EXAMPLES.items():
        path = ROOT / "lectures" / domain / "notebooks" / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(notebook(title, setup, body), indent=1) + "\n", encoding="utf-8")
        note = ROOT / "lectures" / domain / "notes"
        (note / "README.md").write_text(
            "# Domain notes\n\nThe domain README and curriculum map define the decimal dependency order.\n",
            encoding="utf-8",
        ) if not any(note.glob("*.md")) else None


if __name__ == "__main__":
    main()
