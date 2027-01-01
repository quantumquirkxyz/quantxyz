# Quantxyz architecture

Quantxyz separates mathematical primitives from instruments, research
experiments, and publication artifacts. The dependency direction is deliberate:
low-level modules do not import notebooks or project reports.

```mermaid
flowchart TD
    Core[core: monitoring and reproducibility] --> Math[math and numerics]
    Math --> Models[pricing, curves, greeks, econometrics, ML]
    Models --> Systems[backtesting, microstructure, crypto, data engineering]
    Systems --> Experiments[experiments and capstone protocols]
    Experiments --> Curriculum[lectures, projects, papers]
    Tests[tests and validators] --> Math
    Tests --> Systems
    Tests --> Curriculum
```

## Package boundaries

| Layer | Responsibility | Example contract |
|---|---|---|
| `math`, `numerics` | stable numerical primitives | finite differences, linear solves |
| `pricing`, `greeks`, `instruments` | financial equations and payoffs | Black–Scholes price and delta |
| `curves`, `econometrics`, `ml` | estimators and calibration | discount curves, GARCH, purged CV |
| `microstructure`, `backtesting`, `crypto` | event and execution mechanics | order books, costs, AMMs |
| `data_engineering` | provenance and point-in-time rules | manifests, replay, bitemporal filters |
| `experiments`, `capstone` | bounded research protocols | seed, configuration, diagnostics |

## Why the separation matters

A pricing function should not know how a broker submits an order. A notebook may
explain an estimator, but the reusable estimator belongs in `src/quantxyz/` so a
test and a project can call the same implementation. Data contracts sit between
external data and model code, preventing a convenient dataframe transformation
from silently changing the information set.

## Import direction and debugging

When a test fails, start at the lowest failing layer. A wrong payoff is a model
or instrument issue; a wrong net return may be a cost-accounting issue; a wrong
backtest result may be a timestamp or execution issue. Avoid importing from
`tests`, notebooks, or `projects` into production modules. The architecture
validator and `mypy src` make this direction visible.

## Competence check

Trace the call path for a European option from a project notebook to
`black_scholes_price`, then name the first layer where spot, strike, maturity,
rate, and volatility are validated. Explain why the project should not duplicate
that formula.

## Architecture decision records

Cross-cutting design decisions are recorded in [`docs/adr/`](adr/). The
backtesting engine exposes a small deterministic interface while keeping
liquidity allocation, temporal eligibility, and accounting rules behind its
implementation seam. Tests exercise that interface rather than private state.
