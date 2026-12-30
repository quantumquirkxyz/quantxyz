# quantxyz

> A beginner-first, research-grade path from arithmetic to quantitative finance.

## New to Quant Finance? Start Here (Zero to Quant)

Begin with [Domain 00 — Orientation and Scientific Computing](lectures/00-orientation-and-scientific-computing/README.md).
You do not need prior knowledge of stochastic calculus, derivatives, or machine
learning. The curriculum introduces intuition, notation, mathematics, code, and
research discipline in that order.

Quantitative finance uses mathematics, statistics, computation, and market
knowledge to answer measurable questions about prices, risk, portfolios, and
execution. A formula is not evidence by itself: every result must identify its
assumptions, data timestamp, costs, validation method, and limitations.

## Recommended Learning Path

| Order | Learning destination | Purpose |
|---:|---|---|
| 1 | [00 — Orientation](lectures/00-orientation-and-scientific-computing/) | Python, data, compounding, plots, and reproducible experiments |
| 2 | [01 — Mathematical foundations](lectures/01-mathematical-foundations/) and [02 — Probability and statistics](lectures/02-probability-statistics/) | Algebra, calculus, linear algebra, probability, inference, and uncertainty |
| 3 | [05.1 — Market mechanics](lectures/05-market-structure-and-microstructure/5.1-market-structure/) | Orders, quotes, spreads, liquidity, and how prices are formed |
| 4 | [07.1 — Cash flows](lectures/07-fixed-income-rates-and-credit/7.1-time-value-cashflows/) and [06.1–06.2 — Payoffs and trees](lectures/06-derivatives-and-volatility/) | Bonds, discounting, option payoffs, and no-arbitrage intuition |
| 5 | [03 — Stochastic calculus](lectures/03-stochastic-calculus/) and [04 — Numerical methods](lectures/04-numerical-methods-and-simulation/) | Random processes, Itô calculus, simulation, PDEs, and calibration |
| 6 | [06.3–06.10 — Derivatives](lectures/06-derivatives-and-volatility/) and [07.2–07.6 — Rates and credit](lectures/07-fixed-income-rates-and-credit/) | Black–Scholes, Greeks, volatility surfaces, curves, and credit risk |
| 7 | [08 — Econometrics](lectures/08-econometrics-and-time-series/) and [09 — ML and alpha research](lectures/09-machine-learning-and-alpha-research/) | Time series, forecasting, leakage control, and honest model evaluation |
| 8 | [10 — Portfolio and risk](lectures/10-portfolio-risk-and-backtesting/) and [11 — DeFi](lectures/11-digital-assets-and-defi-quant/) | Allocation, execution, stress testing, AMMs, and protocol risk |
| 9 | [12 — Research engineering](lectures/12-data-and-research-engineering/) and [13 — Capstones](lectures/13-end-to-end-capstone-studies/) | Data lineage, reproducibility, publication, and end-to-end studies |

The curriculum places market mechanics before heavy stochastic mathematics:
understanding orders and fills prevents abstract models from becoming detached
from execution reality.

## Five-minute beginner quick start

```bash
git clone https://github.com/quantumquirkxyz/quantxyz.git
cd quantxyz
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev,notebooks]"
jupyter lab lectures/00-orientation-and-scientific-computing/
```

Open the first notebook in `0.1` or `0.2`. Run one cell at a time, write down
the units of every quantity, and compare the result with the worked problem.
Synthetic examples teach mechanics; they are not evidence of profitability.

## Build while you learn

Use the [Python for quants series](docs/python-for-quants/README.md),
[math and LaTeX guide](docs/guides/quant-math-symbols-and-latex-guide.md),
[quant glossary](docs/guides/quant-glossary.md), and
[CI/CD guide](docs/guides/devops-cicd-for-quants.md) alongside the lectures.
Then complete the [guided projects hub](projects/README.md) and choose a
challenge from the [project ideas catalog](projects/project-ideas-catalog.md).
For the graduate extension, use the [advanced quant physics and MFE bridge](docs/guides/advanced-quant-physics-and-mfe.md).

### For contributors

After making a change, run `make quality`. This executes Ruff, mypy, pytest,
the lecture/notebook/LaTeX validators, and worked-example parity checks. The
project workflow is documented in [CONTRIBUTING.md](CONTRIBUTING.md).

## Repository map

- `lectures/` — canonical theory notes, worked problems, and notebooks.
- `src/quantxyz/` — reusable typed quantitative-finance primitives.
- `tests/` — numerical, invariant, boundary, and contract tests.
- `docs/` — roadmap, resources, architecture, and research procedures.
- `research/` and `projects/` — bounded protocols and experiments.
- `papers/latex/` — publication-oriented derivations.
- `governance/` — branch, curriculum, and evidence controls.

## Research boundaries

This repository does not provide live exchange connectivity, private-key
custody, order submission, or a claim of a profitable live strategy. A serious
empirical result requires point-in-time data, realistic costs and slippage,
capacity analysis, leakage-safe validation, independent reproduction, and risk
review.
