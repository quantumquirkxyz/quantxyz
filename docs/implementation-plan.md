# Quant Finance Repository Implementation Plan

## Purpose

This document converts the quantitative-finance roadmap into an executable repository program. Each curriculum gate must produce:

1. mathematical understanding;
2. tested reusable software;
3. an educational artifact;
4. a research artifact with explicit limitations.

The curriculum gates are dependency ordered. Later work may use only capabilities
that have passed the preceding gate. They are governance controls, not the
learner-facing structure; learners should use `lectures/learning-graph.yaml`
and the conceptual Lecture Notes.

## Operating principles

- Theory precedes implementation; implementation precedes empirical claims.
- Educational examples are not automatically research evidence.
- Research protocols freeze primary endpoints before final test evaluation.
- Data must have point-in-time semantics, provenance, licensing, and immutable versions.
- Backtests must model costs, slippage, capacity, latency, and risk limits.
- Every claim must be traceable to code, data, configuration, and validation output.
- One commit represents one independent logical change or newly created file.
- Agents work in bounded scopes and do not self-approve their own artifacts.
- Live trading is out of scope until the production and risk gates are explicitly passed.

## Curriculum-gate map

| Gate | Name | Depends on | Primary output |
|---|---|---|---|
| C0 | Repository foundation | None | Reproducible engineering and research operating system |
| C1 | Mathematics, probability, statistics, and numerics | C0 | Tested mathematical primitives and numerical error report |
| C2 | Stochastic processes and computational finance | C1 | SDE simulators, Monte Carlo, PDE methods, calibration study |
| C3 | Markets and microstructure | C1–C2 | Event-time market-data contracts and execution-cost model |
| C4 | Derivatives and asset pricing | C2–C3 | Pricing, Greeks, curves, volatility surface, hedging project |
| C5 | Econometrics, time series, and ML | C1–C3 | Leakage-aware forecasting research project |
| C6 | Risk and portfolio construction | C4–C5 | Constrained portfolio, stress, and model-risk report |
| C7 | Research, backtesting, execution, crypto, and DeFi | C3–C6 | Cost-aware walk-forward research system |
| C8 | Production and professional practice | C1–C7 | Reproducible monitored decision system and publication release |

## Curriculum gate C0 — Repository foundation

### Scope

Establish the structure, tooling, governance, data contracts, research templates, and CI required for all later work.

### Deliverables

- Python src-layout package and deterministic quality command.
- Research question, protocol, backtest, model-card, risk-report, and paper templates.
- Data provenance and manifest rules.
- Initial Black–Scholes implementation as a tested vertical slice.
- Canonical roadmap and swarm operating rules.

### Promotion gate

Clean installation, linting, type checking, and tests pass. No credentials or generated datasets are tracked. At least one mathematical implementation has invariant tests.

## Curriculum gate C1 — Mathematics, probability, statistics, and numerics

### Prerequisites

Phase 0; working calculus, linear algebra, and Python.

### Theory

Linear algebra, matrix factorizations, spectral theory, conditioning, real-analysis convergence, measure-theoretic probability, conditional expectation, laws of large numbers, central limit theorem, statistical estimation, likelihood, regression, bootstrap, uncertainty, convexity, constrained optimization, and numerical stability.

### Software deliverables

- Numerical linear algebra primitives.
- Constrained optimization primitives.
- Empirical estimators and inference utilities.
- Bootstrap and Monte Carlo convergence tools.
- Reproducibility utilities for seeds, configuration hashes, and run identifiers.

### Educational artifacts

Probability simulation, numerical conditioning, bootstrap, and Monte Carlo convergence notebooks with derivation notes.

### Research artifact

A data-free numerical study separating estimator error, Monte Carlo error, bootstrap uncertainty, and matrix-conditioning effects.

### Promotion gate

Tests cover reconstruction, invariants, limiting cases, reproducibility, confidence-interval coverage, convergence rates, and constraint satisfaction.

## Curriculum gate C2 — Stochastic processes and computational finance

### Prerequisites

Phase 1, ordinary differential equations, and numerical analysis.

### Theory

Brownian motion, filtrations, stopping times, martingales, quadratic variation, Itô calculus, stochastic differential equations, discretization bias, variance reduction, PDE formulation, finite differences, calibration, and sensitivity analysis.

### Deliverables

Brownian and geometric-Brownian simulators, Euler–Maruyama and Milstein schemes, Monte Carlo with variance reduction, finite-difference pricing, and calibration diagnostics.

### Research artifact

A numerical-methods report separating statistical, discretization, calibration, and implementation error.

### Promotion gate

Results reproduce analytical or trusted reference values within declared tolerances across multiple seeds and parameter regimes.

## Curriculum gate C3 — Markets and microstructure

### Prerequisites

Phases 1–2 and event-stream data engineering.

### Theory

Instruments, venues, settlement, limit-order books, matching, queues, spread, adverse selection, liquidity, market impact, auctions, market-data bias, and crypto venue mechanics.

### Deliverables

Typed market-data contracts, event ordering, sequence validation, order-book reconstruction, depth and imbalance metrics, and transaction-cost models.

### Research artifact

A venue-specific microstructure study with data manifest, event-time rules, cost assumptions, and robustness analysis.

### Promotion gate

Market-data results pass timestamp, sequence, duplicate, stale-data, crossed-book, and licensing checks.

## Curriculum gate C4 — Derivatives and asset pricing

### Prerequisites

Phase 2 stochastic computation and Phase 3 market conventions.

### Theory

No-arbitrage, replication, risk-neutral valuation, options, Greeks, implied volatility, volatility surfaces, yield curves, forwards, credit foundations, hedging error, and model risk.

### Deliverables

Instrument interfaces, analytical and numerical pricing, analytic and finite-difference Greeks, volatility-surface diagnostics, and yield-curve representations.

### Research artifact

A volatility or hedging study with model comparison, calibration uncertainty, transaction costs, and stress scenarios.

### Promotion gate

Prices, Greeks, and arbitrage relationships satisfy invariant and regression tests, with assumptions and failure regimes documented.

## Curriculum gate C5 — Econometrics, time series, and machine learning

### Prerequisites

Phase 1 statistics, Phase 3 data, and research governance.

### Theory

Stationarity, dependence, autocorrelation, cointegration, volatility, regimes, factor models, forecasting, leakage, purged validation, embargoes, regularization, calibration, and multiple testing.

### Deliverables

Time-series feature and target builders, chronological and purged splitters, leakage checks, baseline forecasting models, and uncertainty-aware evaluation.

### Research artifact

A preregistered forecasting study with untouched test data, competing benchmarks, cost sensitivity, and negative-result reporting.

### Promotion gate

No model is promoted based on in-sample performance or random cross-validation alone.

## Curriculum gate C6 — Risk and portfolio construction

### Prerequisites

Phases 4–5.

### Theory

Return and covariance estimation, factor risk, concentration, diversification, constrained and robust optimization, VaR, expected shortfall, drawdowns, stress testing, estimation risk, and model risk.

### Deliverables

Return and covariance estimators, constrained portfolio optimizer, risk attribution, limits, drawdown, tail-risk, and stress modules.

### Research artifact

A portfolio study reporting gross and net risk, constraints, turnover, capacity, stress loss, and sensitivity to estimation choices.

### Promotion gate

A portfolio requires explicit constraints, stress tests, risk limits, and uncertainty around estimated inputs.

## Curriculum gate C7 — Research, backtesting, execution, crypto, and DeFi

### Prerequisites

Phases 3–6.

### Theory

Research design, multiple-testing control, walk-forward evaluation, realistic execution, latency, fills, impact, capacity, reconciliation, custody, funding, liquidation, on-chain data, oracle risk, smart contracts, bridges, and protocol incentives.

### Deliverables

Event-driven backtest engine, order and position state machine, cost-aware fill model, walk-forward runner, paper-trading adapter, kill switch, and crypto protocol-risk fields.

### Research artifact

A complete research package classified as unsupported, research-only, paper-trading, or live-eligible.

### Promotion gate

No live credentials, live orders, or performance claims without risk review, reproducibility review, and deployment approval.

## Curriculum gate C8 — Production and professional practice

### Prerequisites

All previous phases.

### Theory and practice

Packaging, deployment, observability, incident response, model governance, change control, monitoring, reproducible releases, publication standards, and communication with research, engineering, risk, and compliance.

### Deliverables

Experiment artifacts, environment and data hashes, monitoring contracts, model and data cards, deployment and rollback procedures, and publication manifests.

### Research artifact

A citable paper or technical report with code, provenance, limitations, and independent reproduction.

### Promotion gate

Another person can reproduce the stated figures and tables from documented code and data versions.

## Cross-phase project ladder

1. Numerical and statistical foundations.
2. Stochastic simulation and Monte Carlo.
3. Order-book reconstruction and execution costs.
4. Black–Scholes, volatility surface, and hedging.
5. Leakage-aware volatility or return forecasting.
6. Constrained portfolio and stress engine.
7. Cost-aware crypto research and backtest system.
8. Reproducible paper and monitored research service.

## Swarm execution cycle

Every work item follows:

    specification -> dependency check -> isolated implementation
    -> tests and evidence -> independent review -> integration
    -> decision log

Agents may not skip specification or validation because a change appears small.

## Definition of done

A phase is complete only when theory, reusable code, tests, educational notebooks, research artifacts, data and environment lineage, independent review, and a recorded phase-gate decision all exist.
