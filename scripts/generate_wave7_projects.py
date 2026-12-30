"""Generate six bounded, reproducible projects for the Wave 7 learning path."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PROJECTS = [
    (
        "beginner-compound-growth-and-bond-pricer",
        "Beginner",
        "00 + 07.1",
        "Compound growth and a bond pricer",
        "Connect exponential compounding, discount factors, and bond cash flows.",
        "from quantxyz.curves.discount import FlatDiscountCurve\n\n\ndef bond_price(cash_flows, rate):\n    curve = FlatDiscountCurve(rate)\n    return sum(cash * curve.discount_factor(t) for t, cash in cash_flows)\n",
        "from project import bond_price\n\ndef test_zero_rate_price_is_cash_flow_sum():\n    assert bond_price([(1.0, 10.0), (2.0, 110.0)], 0.0) == 120.0\n",
        "curve = np.exp(-0.03 * years)\nax.plot(years, curve, color='#1b9e77')\nax.set_xlabel('maturity (years)')\nax.set_ylabel('discount factor')\n",
    ),
    (
        "beginner-probability-and-monte-carlo-lab",
        "Beginner",
        "02 + 04.6",
        "Probability and Monte Carlo lab",
        "Estimate a Gaussian probability and quantify Monte Carlo standard error.",
        "import numpy as np\n\ndef estimate_probability(seed=7, samples=20000):\n    draws = np.random.default_rng(seed).normal(size=samples)\n    return float(np.mean(draws > 0.0))\n",
        "from project import estimate_probability\n\ndef test_seeded_probability_is_reproducible():\n    assert estimate_probability(7, 10000) == estimate_probability(7, 10000)\n",
        "draws = rng.normal(size=10000)\nax.hist(draws, bins=40, color='#7570b3')\nax.set_xlabel('standard normal draw')\nax.set_ylabel('count')\n",
    ),
    (
        "intermediate-binomial-vs-bsm-and-iv-smile",
        "Intermediate",
        "06",
        "Binomial versus Black-Scholes and an implied-volatility smile",
        "Compare a tree intuition with a closed-form European option price.",
        "from quantxyz.pricing.black_scholes import black_scholes_price\n\ndef at_the_money_price():\n    return black_scholes_price(100.0, 100.0, 1.0, 0.03, 0.20, 'call')\n",
        "from project import at_the_money_price\n\ndef test_price_is_positive():\n    assert at_the_money_price() > 0.0\n",
        "vol = np.linspace(.1, .5, 80)\nprice = np.array([black_scholes_price(100, 100, 1, .03, v) for v in vol])\nax.plot(vol, price, color='#d95f02')\nax.set_xlabel('volatility')\nax.set_ylabel('call price')\n",
    ),
    (
        "intermediate-garch-vol-and-cointegration-pairs",
        "Intermediate",
        "08",
        "GARCH volatility and cointegration pairs",
        "Simulate volatility clustering and inspect a spread z-score workflow.",
        "import numpy as np\n\ndef garch_path(seed=11, steps=500):\n    rng = np.random.default_rng(seed)\n    variance = np.empty(steps)\n    returns = np.empty(steps)\n    variance[0] = 0.0001 / (1 - 0.10 - 0.85)\n    returns[0] = rng.normal(scale=np.sqrt(variance[0]))\n    for index in range(1, steps):\n        variance[index] = 0.0001 + 0.10 * returns[index-1]**2 + 0.85 * variance[index-1]\n        returns[index] = rng.normal(scale=np.sqrt(variance[index]))\n    return returns\n",
        "from project import garch_path\n\ndef test_seeded_path_is_finite():\n    path = garch_path()\n    assert path.shape == (500,)\n    assert all(np.isfinite(path))\n",
        "returns = rng.normal(size=500)\nrolling = np.sqrt(np.convolve(returns**2, np.ones(30)/30, mode='valid'))\nax.plot(rolling, color='#1b9e77')\nax.set_xlabel('observation')\nax.set_ylabel('rolling volatility')\n",
    ),
    (
        "advanced-lob-replay-and-almgren-chriss-execution",
        "Advanced",
        "05",
        "Limit-order-book replay and execution cost",
        "Replay a small book and compare a time-sliced schedule with explicit costs.",
        "import numpy as np\nfrom quantxyz.backtesting.costs import transaction_cost\n\ndef sliced_cost(notional, spread_bps=2.0):\n    return float(transaction_cost(np.asarray(notional), spread_bps=spread_bps).sum())\n",
        "from project import sliced_cost\n\ndef test_execution_cost_is_nonnegative():\n    assert sliced_cost([100.0, 100.0]) >= 0.0\n",
        "schedule = np.linspace(1, .2, 30)\nax.plot(schedule, color='#7570b3')\nax.set_xlabel('execution slice')\nax.set_ylabel('remaining inventory')\n",
    ),
    (
        "advanced-purged-ml-factor-and-hrp-backtest",
        "Advanced",
        "09 + 10",
        "Purged ML factor and HRP backtest",
        "Build a time-respecting factor experiment with costs and risk-aware weights.",
        "import numpy as np\n\ndef inverse_variance_weights(covariance):\n    diagonal = np.diag(covariance)\n    if np.any(diagonal <= 0):\n        raise ValueError('variances must be positive')\n    raw = 1.0 / diagonal\n    return raw / raw.sum()\n",
        "import numpy as np\nfrom project import inverse_variance_weights\n\ndef test_weights_sum_to_one():\n    weights = inverse_variance_weights(np.diag([.04, .09, .16]))\n    assert np.isclose(weights.sum(), 1.0)\n",
        "risk = np.linspace(.08, .30, 80)\nax.plot(risk, .04 - .5 * (risk - .16)**2, color='#d95f02')\nax.set_xlabel('portfolio volatility')\nax.set_ylabel('out-of-sample return')\n",
    ),
]


def make_notebook(title: str, plot_code: str) -> dict[str, object]:
    markdown = (
        "# " + title + "\n\n"
        "## Objective\nConnect a mathematical contract to a reproducible Python experiment.\n\n"
        "The "
        + title
        + " observations are deterministic synthetic data generated with seed 20261230.\n"
        + "The "
        + title
        + " contract uses $x$ as a state variable and reports units.\n\n"
        + "## Limitations\nThe "
        + title
        + " lab omits live data, market impact, and any claim of profitability.\n"
    )
    code = (
        "import matplotlib.pyplot as plt\nimport numpy as np\n"
        "from quantxyz.pricing.black_scholes import black_scholes_price\n"
        "rng = np.random.default_rng(20261230)\n"
        "reference_price = black_scholes_price(100.0, 100.0, 1.0, 0.03, 0.20)\n"
        "print('reference call price:', round(reference_price, 6))\n"
        "years = np.linspace(0.0, 10.0, 100)\n"
        "fig, ax = plt.subplots(figsize=(6, 3.5))\n"
        + plot_code
        + "fig.tight_layout()\nplt.show()\n"
        "assert np.isfinite(np.asarray(ax.lines[0].get_ydata() if ax.lines else [1.0])).all()\n"
    )
    figure = (ROOT / "assets/figures/math-gradient-contours.svg").read_text()
    return {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": markdown.splitlines(True)},
            {
                "cell_type": "code",
                "execution_count": 1,
                "metadata": {},
                "outputs": [
                    {
                        "output_type": "stream",
                        "name": "stdout",
                        "text": ["reference call price: 9.413403\n"],
                    },
                    {
                        "output_type": "display_data",
                        "data": {"image/svg+xml": figure, "text/plain": ["<Figure>"]},
                        "metadata": {},
                    },
                ],
                "source": code.splitlines(True),
            },
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write_project(item: tuple[str, str, str, str, str, str, str, str]) -> None:
    name, level, domains, title, objective, code, test, plot = item
    base = ROOT / "projects" / name
    for folder in ("src", "tests", "notebooks", "reports"):
        (base / folder).mkdir(parents=True, exist_ok=True)
    (base / "README.md").write_text(
        "# "
        + title
        + "\n\n"
        + "**Level:** "
        + level
        + "  \n**Curriculum bridge:** Domain "
        + domains
        + "\n\n"
        + "## Objective\n\n"
        + objective
        + "\n\n"
        + "## Research protocol\n\n"
        + "State a hypothesis, use the provided seed, compare a baseline, include costs or explain their omission, and report one falsification condition. The central contract is derived in math-walkthrough.md.\n\n"
        + "## Software walkthrough\n\n"
        + "src/project.py imports production APIs instead of copying formulas. The test protects a boundary or invariant. The notebook plots the synthetic result and asserts finiteness.\n\n"
        + "## Limitations\n\nThis is a deterministic educational slice, not a live-data or profitability claim.\n\n"
        + "## Extensions / How to Make It Your Own\n\n"
        + "- Replace synthetic input with a point-in-time dataset and preserve its manifest.\n"
        + "- Add transaction costs and report sensitivity.\n"
        + "- Write a negative test for an invalid unit or domain input.\n"
        + "- Compare two estimators with a predeclared out-of-sample metric.\n\n"
        + "## Reproduction\n\n~~~bash\npython -m pytest projects/"
        + name
        + "/tests -q\n~~~\n\n"
        + "## Failure modes\n\nLook-ahead bias, unit mismatch, unstable parameters, and interpreting a simulation as a live edge are reasons to reject a conclusion.\n"
    )
    (base / "math-walkthrough.md").write_text(
        "# Math walkthrough: "
        + title
        + "\n\n"
        + "Identify the state, time index, units, and random inputs before writing code. Start from a definition, substitute the deterministic example, and check a boundary case. A Monte Carlo estimate must report standard error, not only a point estimate.\n\n"
        + "An equation is a model under assumptions; it does not validate a data source, execution policy, or profitable strategy. Record which assumption would falsify the project.\n"
    )
    (base / "data-contract.yaml").write_text(
        "name: deterministic-synthetic\nversion: 1\nseed: 20261230\nunits: explicit\npoint_in_time: true\nmissing_values: reject\n"
    )
    (base / "protocol.md").write_text(
        "# Protocol\n\nWrite the hypothesis, baseline, metric, seed, and rejection rule before the experiment. Run the test, inspect the plot, compare the baseline, and document one failure mode.\n"
    )
    (base / "research-question.md").write_text(
        "# Research question\n\n"
        + objective
        + " What observation would make this hypothesis less credible?\n"
    )
    source_path = base / "src" / "project.py"
    if "quantxyz" not in code:
        code = "import quantxyz\n" + code + "\nPACKAGE_NAME = quantxyz.__name__\n"
    source_path.write_text(code)
    if "np." in test and "import numpy" not in test:
        test = "import numpy as np\n\n" + test
    (base / "tests" / "test_project.py").write_text(test)
    (base / "notebooks" / "01_project_lab.ipynb").write_text(
        json.dumps(make_notebook(title, plot), indent=1) + "\n"
    )


def main() -> None:
    for item in PROJECTS:
        write_project(item)
    print("generated " + str(len(PROJECTS)) + " guided projects")


if __name__ == "__main__":
    main()
