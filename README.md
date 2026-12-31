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
| 0 | [00 — Orientation](lectures/00-orientation-and-scientific-computing/) | Python, data, compounding, plots, and reproducible experiments |
| 1 | [01 — Mathematical foundations](lectures/01-mathematical-foundations/) | Algebra, calculus, linear algebra, analysis, and optimization |
| 2 | [02 — Probability and statistics](lectures/02-probability-statistics/) | Probability, inference, dependence, and uncertainty |
| 3 | [03 — Stochastic calculus](lectures/03-stochastic-calculus/) | Brownian motion, martingales, Itô calculus, and SDEs |
| 4 | [04 — Numerical methods](lectures/04-numerical-methods-and-simulation/) | Stability, Monte Carlo, PDEs, solvers, and calibration |
| 5 | [05 — Market structure](lectures/05-market-structure-and-microstructure/) | Orders, quotes, spreads, liquidity, impact, and execution |
| 6 | [06 — Derivatives and volatility](lectures/06-derivatives-and-volatility/) | No-arbitrage, options, Greeks, surfaces, and hedging |
| 7 | [07 — Fixed income, rates, and credit](lectures/07-fixed-income-rates-and-credit/) | Curves, duration, short rates, and credit risk |
| 8 | [08 — Econometrics and time series](lectures/08-econometrics-and-time-series/) | Stationarity, ARIMA, GARCH, cointegration, and forecasting |
| 9 | [09 — Machine learning and alpha research](lectures/09-machine-learning-and-alpha-research/) | Factors, leakage control, validation, and ML |
| 10 | [10 — Portfolio risk and backtesting](lectures/10-portfolio-risk-and-backtesting/) | Allocation, risk, costs, capacity, and diagnostics |
| 11 | [11 — Digital assets and DeFi](lectures/11-digital-assets-and-defi-quant/) | Perpetuals, AMMs, on-chain risk, and MEV |
| 12 | [12 — Research engineering](lectures/12-data-and-research-engineering/) | Data contracts, provenance, testing, and publication |
| 13 | [13 — End-to-end capstones](lectures/13-end-to-end-capstone-studies/) | Integrated studies and clean-room reproduction |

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
