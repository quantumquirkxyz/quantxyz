# Lecture Notes

This is the canonical learner-facing curriculum for quantxyz.

The repository's former numbered structure is retained only for historical
traceability and dependency governance. Learners should navigate by conceptual
track. Each track moves from definitions and intuition to mathematical
derivation, worked calculations, implementation, visual diagnostics, and
research limitations.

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

## Hierarchical conceptual tracks

| Track | Scope | Entry point |
|---|---|---|
| 00. Orientation and scientific computing | Finance vocabulary, compounding, Python, data, notebooks | [Track 00](00-orientation-and-scientific-computing/README.md) |
| 01. Mathematical foundations | Calculus, linear algebra, analysis, optimization | [Track 01](01-mathematical-foundations/README.md) |
| 02. Probability and statistics | Probability spaces, estimation, inference, dependence | [Track 02](02-probability-statistics/README.md) |
| 03. Stochastic calculus | Brownian motion, Itô calculus, SDEs, martingales | [Track 03](03-stochastic-calculus/README.md) |
| 04. Numerical methods and simulation | Error, Monte Carlo, PDEs, solvers, calibration | [Track 04](04-numerical-methods-and-simulation/README.md) |
| 05. Market structure and microstructure | Instruments, order books, liquidity, impact, execution | [Track 05](05-market-structure-and-microstructure/README.md) |
| 06. Derivatives and volatility | No-arbitrage, options, Greeks, surfaces, hedging | [Track 06](06-derivatives-and-volatility/README.md) |
| 07. Fixed income, rates, and credit | Curves, duration, short rates, credit risk | [Track 07](07-fixed-income-rates-and-credit/README.md) |
| 08. Econometrics and time series | Stationarity, ARIMA, GARCH, cointegration | [Track 08](08-econometrics-and-time-series/README.md) |
| 09. Machine learning and alpha research | Factors, validation, features, ML, RMT | [Track 09](09-machine-learning-and-alpha-research/README.md) |
| 10. Portfolio risk and backtesting | Allocation, risk, costs, engines, diagnostics | [Track 10](10-portfolio-risk-and-backtesting/README.md) |
| 11. Digital assets and DeFi quant | Perpetuals, AMMs, LVR, on-chain risk, MEV | [Track 11](11-digital-assets-and-defi-quant/README.md) |
| 12. Data and research engineering | Data contracts, provenance, testing, publication | [Track 12](12-data-and-research-engineering/README.md) |
| 13. End-to-end capstones | Integrated research studies and clean-room reproduction | [Track 13](13-end-to-end-capstone-studies/README.md) |

## Dependency graph

The track order is a learning dependency graph, not a schedule. A learner may revisit earlier tracks when a later derivation requires a missing prerequisite.

```mermaid
flowchart TD
    A["Orientation"] --> B["Mathematical foundations"]
    B --> C["Probability and statistics"]
    C --> D["Stochastic calculus"]
    B --> E["Numerical methods"]
    D --> F["Derivatives and volatility"]
    C --> G["Econometrics and time series"]
    F --> H["Portfolio risk and backtesting"]
    G --> I["Machine learning and alpha research"]
    H --> J["Digital assets and DeFi"]
    I --> K["Research engineering"]
    J --> L["Capstones"]
```

## Relationship to the legacy phase map

Legacy phase documents are preserved under [`docs/archive/legacy-phases/`](../docs/archive/legacy-phases/) and indexed by the [migration map](../docs/migration/legacy-phase-map.md). They remain useful for provenance and implementation history, but the lecture tree is the primary learning interface.
