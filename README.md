# quantxyz

> An open-source environment for learning, researching, developing, evaluating, and sharing quantitative finance methods, models, and strategies.

## About quantxyz

quantxyz is an open-source quantitative research and development repository. It
combines mathematical foundations, statistical and econometric methods,
scientific computing, reusable Python implementations, research protocols, and
publicly reproducible artifacts. The repository is designed for students,
developers, researchers, and practitioners studying the intersection of:

- mathematics, probability, statistics, and numerical methods;
- computer science, software engineering, and data engineering;
- quantitative finance, computational finance, and financial markets;
- econometrics, time-series analysis, machine learning, and artificial intelligence;
- market microstructure, digital assets, and decentralized finance.

The repository contains three complementary kinds of work: educational
resources that explain concepts, reusable implementations under
src/quantxyz/, and bounded research experiments and applied projects with
explicit protocols and validation evidence.

## Mission and objectives

The mission of quantxyz is to provide an open, reproducible, and collaborative
environment for learning, researching, developing, evaluating, documenting, and
sharing quantitative finance methods and software.

Its objectives are to:

1. develop theoretical and practical quantitative-finance knowledge;
2. investigate mathematical models, statistical methods, algorithms, and hypotheses;
3. design and implement quantitative strategies as research objects;
4. evaluate methods with simulation, backtesting, benchmarking, and statistical validation;
5. preserve assumptions, data provenance, experimental traces, and limitations;
6. publish understandable mathematical, technical, and empirical documentation;
7. share reusable open-source implementations and research artifacts; and
8. support technical collaboration and exchange of research knowledge.

## Research and development scope

The repository supports research into mathematical models, historical market
data, portfolio construction, risk, execution, transaction costs, liquidity,
market impact, and trading infrastructure. It also includes numerical methods,
scientific benchmarking, machine-learning experiments, digital-asset research,
DeFi mechanisms, and reproducible computational studies.

Research into an operational trading system is in scope when it studies its
models, data, algorithms, or mechanics. Operational financial services are not
part of the current repository scope; see [Research boundaries](#research-boundaries).

## New to quantitative finance? Start here

Begin with [Domain 00 — Orientation and Scientific Computing](lectures/00-orientation-and-scientific-computing/README.md).
You do not need prior knowledge of stochastic calculus, derivatives, or machine
learning. The curriculum introduces intuition, notation, mathematics, code, and
research discipline in that order. Contributors may participate at any level;
the learning path is guidance, not a prerequisite for contribution.

Quantitative finance uses mathematics, statistics, computation, and market
knowledge to answer measurable questions about prices, risk, portfolios, and
execution. A formula, a chart, or a backtest is not evidence by itself: results
must state their assumptions, data timestamp semantics, costs, validation method,
and limitations.

## Recommended learning path

<!-- curriculum-index:start -->
| Order | Learning destination | Purpose |
|---:|---|---|
| 0 | [00 — Orientation and Scientific Computing](lectures/00-orientation-and-scientific-computing/) | Python, data, compounding, plots, and reproducible experiments |
| 1 | [01 — Mathematical Foundations](lectures/01-mathematical-foundations/) | Algebra, calculus, linear algebra, analysis, and optimization |
| 2 | [02 — Probability and Statistics](lectures/02-probability-statistics/) | Probability, inference, dependence, and uncertainty |
| 3 | [03 — Stochastic Processes and Calculus](lectures/03-stochastic-calculus/) | Brownian motion, martingales, Itô calculus, and SDEs |
| 4 | [04 — Numerical Methods and Simulation](lectures/04-numerical-methods-and-simulation/) | Stability, Monte Carlo, PDEs, solvers, and calibration |
| 5 | [05 — Market Structure and Microstructure](lectures/05-market-structure-and-microstructure/) | Orders, quotes, spreads, liquidity, impact, and execution |
| 6 | [06 — Derivatives and Volatility](lectures/06-derivatives-and-volatility/) | No-arbitrage, options, Greeks, surfaces, and hedging |
| 7 | [07 — Fixed Income, Rates, and Credit](lectures/07-fixed-income-rates-and-credit/) | Curves, duration, short rates, and credit risk |
| 8 | [08 — Econometrics and Time Series](lectures/08-econometrics-and-time-series/) | Stationarity, ARIMA, GARCH, cointegration, and forecasting |
| 9 | [09 — Machine Learning and Alpha Research](lectures/09-machine-learning-and-alpha-research/) | Factors, leakage control, validation, and ML |
| 10 | [10 — Portfolio Risk and Backtesting](lectures/10-portfolio-risk-and-backtesting/) | Allocation, risk, costs, capacity, and diagnostics |
| 11 | [11 — Digital Assets and DeFi Quantitative Research](lectures/11-digital-assets-and-defi-quant/) | Perpetuals, AMMs, on-chain risk, and MEV |
| 12 | [12 — Data and Research Engineering](lectures/12-data-and-research-engineering/) | Data contracts, provenance, testing, and publication |
| 13 | [13 — End-to-End Capstone Studies](lectures/13-end-to-end-capstone-studies/) | Integrated studies and clean-room reproduction |
<!-- curriculum-index:end -->

The curriculum moves from orientation and mathematical foundations through
probability, stochastic calculus, and numerical methods before market structure,
derivatives, and research engineering. This ordering expresses prerequisites;
it does not require every reader to complete every domain before building or
contributing.

## Five-minute quick start

    git clone https://github.com/quantumquirkxyz/quantxyz.git
    cd quantxyz
    uv sync --locked --all-extras
    jupyter lab lectures/00-orientation-and-scientific-computing/

The locked uv command is the canonical development installation. If uv is not
installed, follow the official Astral installation instructions first; do not
replace the locked workflow with an unconstrained dependency installation.
Open a notebook in 0.1 or 0.2, run one cell at a time, record the units of each
quantity, and compare the result with the worked problem. Synthetic examples
teach mechanics; they are not empirical market evidence or evidence of
profitability.

## Build while you learn

Use the [Python for quants series](docs/python-for-quants/README.md),
[math and LaTeX guide](docs/guides/quant-math-symbols-and-latex-guide.md),
[quant glossary](docs/guides/quant-glossary.md), and
[CI/CD guide](docs/guides/devops-cicd-for-quants.md) alongside the lectures.
Then explore the [guided projects hub](projects/README.md), choose a challenge
from the [project ideas catalog](projects/project-ideas-catalog.md), or use the
[advanced quant physics and MFE bridge](docs/guides/advanced-quant-physics-and-mfe.md).

## Research workflow

The repository documents a research lifecycle rather than promising an
automatic path from an idea to a profitable strategy:

~~~mermaid
flowchart TD
    A[Research question] --> B[Mathematical formulation]
    B --> C[Data selection and provenance]
    C --> D[Experimental design]
    D --> E[Implementation]
    E --> F[Testing and simulation]
    F --> G[Backtesting and validation]
    G --> H[Evaluation and limitations]
    H --> I[Documentation and reproduction]
~~~

The detailed lifecycle is in [docs/research-lifecycle.md](docs/research-lifecycle.md).
The [research operating system](research/README.md) connects questions,
protocols, manifests, implementations, outputs, risk reviews, and reports.
Exploratory notebooks are useful for discovery; confirmatory work should run
from versioned code and a frozen protocol.

## Repository architecture

| Directory | Role |
|---|---|
| [lectures/](lectures/) | Theory notes, worked problems, references, and notebooks for the curriculum. |
| [src/quantxyz/](src/quantxyz/) | Reusable, typed quantitative-finance implementations. |
| [tests/](tests/) | Numerical, invariant, boundary, and contract tests. |
| [docs/](docs/) | Roadmaps, resources, architecture, research procedures, and audits. |
| [research/](research/) | Questions, protocols, experiments, reports, and research evidence. |
| [projects/](projects/) | Applied studies with research questions, protocols, code, and results. |
| [papers/latex/](papers/latex/) | Publication-oriented mathematical derivations. |
| [governance/](governance/) | Work items, curriculum gates, evidence registries, and research controls. |

The intended separation is deliberate: lectures explain; src/quantxyz/ provides
reusable implementations; projects and research experiments apply those
implementations under explicit protocols; tests and validators check software
and artifact invariants; papers and reports communicate results; and governance
records the evidence and controls needed to interpret them. The architectural
rationale is documented in [docs/architecture.md](docs/architecture.md).

## Research standards and reproducibility

Research and software changes should make the following visible:

- mathematical and numerical correctness;
- data provenance, licensing, and point-in-time semantics;
- deterministic or explicitly seeded execution where applicable;
- leakage prevention and chronological or purged validation;
- realistic costs, slippage, capacity, and risk exposures for strategy studies;
- experiment traceability through configurations, manifests, commits, and outputs;
- uncertainty, failure modes, negative results, and limitations; and
- independent reproduction before strong empirical conclusions are published.

See the [research lifecycle](docs/research-lifecycle.md),
[data requirements](docs/research/data-requirements.md),
[empirical validation protocol](docs/research/empirical-validation-protocol.md),
and [research governance](governance/README.md) for the detailed standards.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a change. It defines
the work-item, research-evidence, branch, commit, and pull-request conventions.
After making a change, run:

    make quality

This command runs Ruff, formatting checks, mypy, pytest, lecture/notebook/LaTeX
validators, worked-example checks, and governance validation. The CI workflow
also checks internal Markdown links, the generated curriculum index, the
release manifest, and package importability.

## Research boundaries

quantxyz is an educational and research-oriented open-source repository. It is
not:

- an autonomous investment manager or capital-management platform;
- a live trading bot or trading service;
- a financial product or a service that promises profitability;
- a custody or exchange-execution platform; or
- a system that manages user capital, private keys, exchange credentials, or funds.

The repository does not currently provide live exchange order execution,
autonomous real-money trading, private-key custody, user-fund custody, exchange
credential management, or guarantees of profitability or future performance.
Studying execution algorithms, order books, transaction costs, liquidity, market
impact, and trading infrastructure remains within the research scope.

Backtest results do not establish future performance. In-sample performance does
not establish out-of-sample validity, and synthetic data is not empirical market
evidence. A strategy does not need to be profitable to produce useful research:
failed experiments, rejected hypotheses, and negative results are valid outcomes
when their assumptions, causes, and limitations are documented.

## License and citation

The code and documentation are released under the [MIT License](LICENSE).
For academic or other formal use, follow the citation metadata in
[CITATION.cff](CITATION.cff).
