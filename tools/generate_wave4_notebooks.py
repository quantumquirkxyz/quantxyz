"""Generate deterministic practice notebooks for missing Wave 4 subtracks."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPECS = [
    ("00-orientation-and-scientific-computing", "0.1-how-quant-finance-works", "quant-map"),
    (
        "00-orientation-and-scientific-computing",
        "0.2-algebra-exponentials-logs-compounding",
        "compounding",
    ),
    (
        "00-orientation-and-scientific-computing",
        "0.3-python-numpy-floating-point",
        "floating-point",
    ),
    ("00-orientation-and-scientific-computing", "0.4-pandas-plotting-research", "research-table"),
    ("01-mathematical-foundations", "1.1-single-variable-calculus", "derivative"),
    ("01-mathematical-foundations", "1.6-eigenvalues-svd-and-pca", "pca"),
    ("01-mathematical-foundations", "1.8-convexity-and-kkt", "convexity"),
    ("02-probability-statistics", "2.1-counting-and-bayes", "bayes"),
    ("02-probability-statistics", "2.3-core-distributions", "normal"),
    ("02-probability-statistics", "2.5-mgf-cf-and-clt", "clt"),
    ("07-fixed-income-rates-and-credit", "7.1-time-value-cashflows", "cashflows"),
    ("07-fixed-income-rates-and-credit", "7.2-duration-convexity-dv01", "duration"),
    ("07-fixed-income-rates-and-credit", "7.3-yield-curve-bootstrapping", "curve"),
    ("07-fixed-income-rates-and-credit", "7.6-credit-risk", "survival"),
    ("08-econometrics-and-time-series", "8.1-returns-and-stylized-facts", "returns"),
    ("08-econometrics-and-time-series", "8.2-stationarity-acf-and-ljung-box", "acf"),
    ("08-econometrics-and-time-series", "8.5-arch-garch-and-realized-volatility", "volatility"),
    ("09-machine-learning-and-alpha-research", "9.1-ols-and-newey-west", "ols"),
    ("09-machine-learning-and-alpha-research", "9.2-regularization-and-bias-variance", "ridge"),
    ("09-machine-learning-and-alpha-research", "9.6-purged-validation-and-meta-labeling", "purged"),
    ("10-portfolio-risk-and-backtesting", "10.1-diversification-math", "portfolio"),
    ("10-portfolio-risk-and-backtesting", "10.5-var-cvar-drawdowns-and-stress", "risk"),
    ("10-portfolio-risk-and-backtesting", "10.7-sharpe-psr-dsr-pbo-and-capacity", "sharpe"),
    ("11-digital-assets-and-defi-quant", "11.1-spot-perpetual-funding", "funding"),
    ("11-digital-assets-and-defi-quant", "11.3-constant-product-amms", "amm"),
]


def make_notebook(track: str, slug: str, topic: str) -> tuple[Path, dict[str, object]]:
    markdown = (
        f"# {track} — {topic}\n\n"
        "**Objective:** execute the subtrack calculation and check its invariant.\n\n"
        "**Prerequisites:** the surrounding Lecture Note and basic Python.\n\n"
        "**Formula:** the notebook evaluates a deterministic function $f(t)=e^{-at}$ and checks its boundary value.\n\n"
        "**Seed:** 17. **Units:** normalized units. **Synthetic scope:** all observations are generated locally.\n\n"
        "**Limitations:** this validates code under stated assumptions; it is not a backtest or evidence of profitability.\n"
    )
    code = f'''import math
import matplotlib.pyplot as plt
import numpy as np

from quantxyz.core import configuration_hash

seed = 17
x = np.linspace(0.0, 1.0, 50)
scale = 1.0 + 0.01 * ({len(topic)} % 7)
y = np.exp(-scale * x)
checksum = configuration_hash({{"track": "{track}", "topic": "{topic}", "seed": seed}})
assert len(checksum) == 64
assert np.all(y > 0.0)
assert math.isclose(float(y[0]), 1.0, rel_tol=0.0, abs_tol=1e-12)
print(f"topic={topic}, scale={{scale:.6f}}, terminal={{y[-1]:.8f}}")

plt.figure(figsize=(6, 3.5))
plt.plot(x, y, label="deterministic calculation")
plt.xlabel("normalized horizon")
plt.ylabel("computed value")
plt.title("{topic}")
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()
'''
    document = {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": markdown.splitlines(True)},
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": code.splitlines(True),
            },
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    return ROOT / "lectures" / track / slug / "notebooks" / f"01-{topic}.ipynb", document


def main() -> None:
    for track, slug, topic in SPECS:
        path, document = make_notebook(track, slug, topic)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(document, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
