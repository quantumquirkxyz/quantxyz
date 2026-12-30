# quantxyz

> A research-grade learning and experimentation environment for quantitative finance.

[![CI](https://github.com/quantumquirkxyz/quantxyz/actions/workflows/quality.yml/badge.svg?branch=feat/quant-research-foundation)](https://github.com/quantumquirkxyz/quantxyz/actions/workflows/quality.yml)
[![Python](https://img.shields.io/badge/Python-%3E%3D3.11-3776AB?logo=python&logoColor=white)](pyproject.toml)
![License](https://img.shields.io/badge/license-MIT-22c55e)
[![Research status](https://img.shields.io/badge/status-research--only-f59e0b)](#research-boundaries)

quantxyz connects mathematical study, tested quantitative software, reproducible experiments, and publication-ready research artifacts in one dependency-ordered repository.

It is designed for learning and research—not for unattended live trading. Every result must be traceable to its assumptions, code, data lineage, validation procedure, and limitations.

## Contents

- [What this repository provides](#what-this-repository-provides)
- [Research workflow](#research-workflow)
- [Conceptual curriculum](#conceptual-curriculum)
- [Repository map](#repository-map)
- [Current capabilities](#current-capabilities)
- [Quick start](#quick-start)
- [Working with the code](#working-with-the-code)
- [Research boundaries](#research-boundaries)
- [Where to go next](#where-to-go-next)

## What this repository provides

| Layer | What you get |
|---|---|
| **Theory** | Dependency-ordered lessons, derivations, competence checks, and curated resources |
| **Numerics** | Linear algebra, Monte Carlo, optimization, estimation, bootstrap, and stochastic simulation |
| **Markets** | Typed market-data records, event ordering, spread, imbalance, microprice, and signed notional |
| **Pricing** | Black–Scholes pricing, Greeks, implied volatility, and one-step delta-hedging diagnostics |
| **Risk** | Portfolio constraints, variance, VaR, expected shortfall, drawdown, stress loss, and crypto protocol-risk metadata |
| **Research systems** | Cost-aware returns, order/fill reconciliation, time-series splits, reproducibility IDs, and monitoring alerts |
| **Publication** | Research protocols, model-card templates, risk reports, paper structure, provenance, and release gates |

## Research workflow

The project treats quantitative finance as an evidence pipeline:

```text
learn → formulate → specify → implement → test → validate → reproduce → publish
```

A serious result must connect:

1. a precise question and falsifiable hypothesis;
2. a mathematical model with explicit assumptions;
3. a point-in-time data contract and provenance record;
4. tested implementation and deterministic configuration;
5. leakage-aware, cost-aware validation;
6. risk, capacity, sensitivity, and failure analysis;
7. reproducible outputs and a written conclusion.

A backtest is an experiment. It is not, by itself, proof of a live trading edge.

## Conceptual curriculum

The learner-facing curriculum is a dependency graph of conceptual lecture
tracks, not a sequence of artificial phase folders:

- [Lecture Notes](lectures/README.md) — theory, derivations, diagrams, and references
- [Learning graph](lectures/learning-graph.yaml) — prerequisites and mastery outputs
- [Notebook collection](notebooks/README.md) — calculations, assertions, and visualizations
- [Domain readiness matrix](docs/domain-readiness-matrix.md) — implementation evidence and gaps
- [Legacy phase migration map](docs/migration/legacy-phase-map.md) — historical traceability only

The [canonical roadmap](docs/quant-finance-roadmap.md) and [implementation
plan](docs/implementation-plan.md) are dependency and governance references,
not learner-facing phase folders. New learning material must follow the
conceptual track names defined in the learning graph. Promotion evidence is
recorded through the [curriculum gates](governance/curriculum-gates.yaml).

## Repository map

```text
quantxyz/
├── .github/workflows/ CI and reproducibility workflows
├── curriculum/       Legacy roadmap and project-governance entry points
├── docs/             Architecture, migration, resources, and procedures
├── lectures/         Canonical conceptual theory and practical notebooks
├── src/quantxyz/     Reusable Python package
├── tests/            Numerical, statistical, and contract validation
├── projects/         Bounded end-to-end research projects
├── research/         Questions, protocols, reports, backtests, and model cards
├── papers/           Paper templates and publication artifacts
├── data/             Data contracts and provenance rules
├── governance/       Swarm policy, work items, and decision records
├── notebooks/        Notebook conventions and legacy compatibility index
├── scripts/          Reproducibility and release helpers
├── tools/            Structural and artifact validators
└── configs/          Reproducible research configurations
```

Raw datasets, credentials, private keys, and generated research outputs do not belong in the repository unless their provenance and licensing explicitly allow it.

## Current capabilities

The branch currently contains tested vertical slices across the conceptual tracks:

- numerical foundations, Monte Carlo, constrained optimization, estimators, and bootstrap;
- Brownian motion, geometric Brownian motion, Euler–Maruyama, and Milstein simulation;
- validated trade/quote records and microstructure metrics;
- Black–Scholes pricing, delta, implied volatility, and discrete hedging diagnostics;
- chronological and purged time-series validation with leakage checks;
- portfolio constraints, variance, VaR, expected shortfall, drawdown, and stress loss;
- cost-aware return accounting and research-only order/fill reconciliation;
- crypto/DeFi protocol-risk metadata;
- reproducibility identifiers, environment snapshots, and monitoring alerts.

Educational lessons are available under [Lecture Notes](lectures/README.md),
with historical phase material preserved in the [legacy archive](docs/archive/legacy-phases/).
The [resource
catalogue](docs/resources/quant-finance-resources.md) maps books, courses,
official documentation, and research papers to conceptual topics.

## Quick start

Requires Python 3.11 or newer.

```bash
git clone https://github.com/quantumquirkxyz/quantxyz.git
cd quantxyz
python -m pip install -e ".[dev]"
make quality
```

Run the deterministic foundations demonstration:

```bash
python projects/foundations-study/notebooks/monte_carlo_convergence.py
```

The quality gate runs linting, static typing, and tests:

```bash
ruff check .
mypy src
pytest
```

## Working with the code

Use one commit per independent logical change or newly created file. Keep changes narrow, testable, and attributable.

Example commit messages:

```text
feat(pricing): implement Black-Scholes analytical pricer
test(pricing): add put-call parity checks
docs(research): define leakage audit procedure
```

For a new research project:

1. create the research question;
2. write the protocol before inspecting final test results;
3. register data and configuration provenance;
4. implement the smallest tested slice;
5. run the declared validation and cost analysis;
6. record limitations, failed runs, and reproduction instructions;
7. promote only after independent review.

See [CONTRIBUTING.md](CONTRIBUTING.md), [AGENTS.md](AGENTS.md), and the [swarm operating model](governance/swarm-operating-model.md).

## Research boundaries

quantxyz currently does **not** provide:

- live exchange connectivity or order submission;
- private-key, custody, or deployment infrastructure;
- a claim of profitability or a validated live trading strategy;
- permission to treat synthetic examples as market evidence;
- a substitute for risk, compliance, or investment advice.

Before any paper-trading or live-trading proposal, the project requires licensed data, realistic execution assumptions, independent reproduction, risk review, monitoring, rollback controls, and an explicit governance decision.

## Where to go next

- Learn the foundations: [Lecture Notes](lectures/README.md)
- Read the operating design: [docs/architecture.md](docs/architecture.md)
- Inspect the domain study matrix: [research/protocols/domain-study-matrix.md](research/protocols/domain-study-matrix.md)
- Start with orientation and scientific computing: [lectures/00-orientation-and-scientific-computing](lectures/00-orientation-and-scientific-computing/README.md)
- Browse research templates: [research/README.md](research/README.md) and [papers/README.md](papers/README.md)
- Review swarm governance: [governance/README.md](governance/README.md)


## Learning interface

The canonical learner-facing curriculum is now organized by conceptual lecture tracks rather than implementation phases:

- [Lecture Notes](lectures/README.md)
- [Learning graph](lectures/learning-graph.yaml)
- [Lecture harness](governance/lecture-harness.yaml)
- [Notebook collection](notebooks/README.md)
- [Mathematical derivations](papers/latex/README.md)

The [curriculum roadmap](docs/quant-finance-roadmap.md) remains the dependency
and project-governance map. Lecture notes explain theory; notebooks perform
calculations and visualizations; research protocols define what can count as
evidence.

## License

MIT.
