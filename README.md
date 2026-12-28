# quantxyz

A reproducible environment for learning quantitative finance, building research-grade projects, and producing citable research artifacts.

The repository follows a dependency-ordered path from mathematical foundations to stochastic modelling, derivatives, market microstructure, econometrics, machine learning, portfolio construction, crypto/DeFi, execution, and production research systems.

## Research standard

Every serious result should connect:

1. a precise question and falsifiable hypothesis;
2. a documented data contract with point-in-time semantics;
3. a mathematical model and explicit assumptions;
4. tested implementation;
5. leakage-aware, cost-aware validation;
6. risk, capacity, and failure analysis;
7. reproducible artifacts and a written conclusion.

A backtest is an experiment, not proof of a live trading edge.

## Repository map

| Area | Purpose |
|---|---|
| curriculum/ | Learning phases, prerequisites, and competence checks |
| docs/ | Architecture, roadmap, and research operating procedures |
| src/quantxyz/ | Tested reusable Python code |
| notebooks/ | Teaching and exploratory analysis |
| projects/ | Bounded end-to-end quantitative projects |
| papers/ | Protocols, reviews, drafts, and research outputs |
| data/ | Data contracts and provenance rules; raw data stays local |
| research/ | Questions, protocols, experiments, backtests, and risk artifacts |
| governance/ | Swarm rules, decision logs, and review gates |
| tests/ | Unit, integration, numerical, and statistical validation |

## Learning path

| Phase | Core capability |
|---|---|
| 1 | Mathematical and probabilistic maturity |
| 2 | Stochastic processes and numerical computation |
| 3 | Markets and microstructure |
| 4 | Derivatives and asset pricing |
| 5 | Econometrics, time series, and machine learning |
| 6 | Risk and portfolio construction |
| 7 | Research, backtesting, execution, and crypto/DeFi |
| 8 | Production and professional practice |

Read the [implementation plan](docs/implementation-plan.md), [canonical roadmap](docs/quant-finance-roadmap.md), and [swarm operating model](governance/swarm-operating-model.md).

## Current implementation

Phase 0 is established. Phase 1 has begun with:

- validated linear-algebra primitives;
- empirical estimators;
- reproducible bootstrap intervals;
- invariant tests;
- the data-free foundations project specification.

See [projects/phase-01-foundations](projects/phase-01-foundations/README.md).

## Local development

Requires Python 3.11 or newer.

    python -m pip install -e ".[dev]"
    make quality

The core package is intentionally lightweight. Optional research, notebook, market-data, and machine-learning dependencies should be introduced only when a project needs them.

## Contribution model

Use one commit per independent logical change or newly created file. Commit messages should identify the artifact and intent, for example:

    feat(pricing): implement Black-Scholes analytical pricer
    test(pricing): add put-call parity checks
    docs(research): define leakage audit procedure

Work on an isolated branch, run the quality gate, and keep generated data and credentials out of Git. See AGENTS.md and governance/swarm-operating-model.md for repository engineering rules.

## License

MIT.
