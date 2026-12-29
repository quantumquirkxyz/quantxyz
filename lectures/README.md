# Lecture Notes

This is the canonical learner-facing curriculum for quantxyz.

The repository's former Phase 1–8 structure remains useful for dependency tracking and implementation gates, but learners should navigate by conceptual track. Each track moves from definitions and intuition to mathematical derivation, worked calculations, implementation, visual diagnostics, and research limitations.

## Learning contract

Every lecture module contains:

- a learning objective and prerequisites;
- definitions before symbols are used;
- complete derivations with no skipped algebraic steps;
- a diagram or conceptual map when relationships are non-linear;
- bibliographic references and source links;
- a practical notebook;
- a competence check;
- assumptions, failure modes, and limitations.

Every practical notebook contains:

- deterministic synthetic or fixture data unless an approved data manifest is present;
- explicit units, conventions, and random seeds;
- calculations shown step by step;
- at least one relevant visualization when the topic is visualizable;
- assertions or invariant checks;
- a clear statement that the result is educational or research-only.

## Conceptual tracks

| Track | Scope | Entry point |
|---|---|---|
| 01. Mathematical foundations | Linear algebra, calculus, analysis, optimization, numerical stability | [Track 01](01-mathematical-foundations/README.md) |
| 02. Probability and statistics | Probability spaces, estimation, inference, bootstrap, dependence | [Track 02](02-probability-statistics/README.md) |
| 03. Stochastic computation | Brownian motion, Itô calculus, SDEs, Monte Carlo, PDEs | [Track 03](03-stochastic-computation/README.md) |
| 04. Markets and microstructure | Instruments, venues, order books, liquidity, impact, execution | [Track 04](04-markets-microstructure/README.md) |
| 05. Derivatives and asset pricing | No-arbitrage, options, curves, volatility, Greeks, hedging | [Track 05](05-derivatives-asset-pricing/README.md) |
| 06. Econometrics and machine learning | Time series, leakage, forecasting, ML, uncertainty, multiple testing | [Track 06](06-econometrics-machine-learning/README.md) |
| 07. Risk, portfolios, execution, and digital assets | Risk, optimization, capacity, backtesting, crypto and DeFi | [Track 07](07-risk-portfolios-execution-digital-assets/README.md) |
| 08. Research engineering and publication | Reproducibility, model risk, monitoring, provenance, papers | [Track 08](08-research-engineering-publication/README.md) |

## Dependency graph

The track order is a learning dependency graph, not a schedule. A learner may revisit earlier tracks when a later derivation requires a missing prerequisite.

```mermaid
flowchart TD
    A["Mathematical foundations"] --> B["Probability and statistics"]
    B --> C["Stochastic computation"]
    C --> D["Derivatives and asset pricing"]
    B --> E["Econometrics and machine learning"]
    D --> F["Risk, portfolios, execution, and digital assets"]
    E --> F
    F --> G["Research engineering and publication"]
    D --> G
```

## Relationship to the legacy phase map

The legacy phase documents under `docs/phases/` and `curriculum/roadmap.md` remain authoritative for dependency gates and implementation history. They are linked from each lecture track where relevant. The lecture tree is the primary interface for learning; the phase tree is the primary interface for project governance.
