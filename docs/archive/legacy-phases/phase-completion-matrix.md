# Legacy phase completion matrix

This file is retained for historical references. The current learner-facing
status is maintained in the [domain readiness matrix](../../domain-readiness-matrix.md)
and the [legacy phase migration map](../../migration/legacy-phase-map.md).

This matrix distinguishes implemented vertical slices from fully completed phases. A phase is not complete until code, educational artifacts, research evidence, independent reproduction, and its promotion gate all exist.

| Phase | Implemented slice | Missing for completion | Current gate |
|---|---|---|---|
| 1. Foundations | Linear algebra, estimators, bootstrap, Monte Carlo, constrained optimization, tests, protocol, educational lesson | Completed executable study artifacts, coverage/convergence report, clean reproduction, gate decision | In progress |
| 2. Stochastic computation | Seeded Brownian/GBM simulation, Euler/Milstein schemes, tests, educational lesson | Paired convergence study, Monte Carlo pricing, PDE methods, calibration study, gate decision | Vertical slice |
| 3. Microstructure | Validated trade/quote records, ordering checks, spread, microprice, imbalance, signed notional, educational lesson | Snapshot/delta reconstruction, licensed venue manifest, replay study, execution-cost report, gate decision | Vertical slice |
| 4. Derivatives | Black–Scholes price/delta, implied volatility, one-step hedge diagnostic, educational lesson | Instrument layer, curves, volatility surfaces, arbitrage diagnostics, hedging study, model card, gate decision | Vertical slice |
| 5. Econometrics/ML | Chronological and purged splits, feature-time leakage checks, educational lesson | Feature builders, baseline models, preregistered forecasting study, uncertainty and cost analysis, gate decision | Vertical slice |
| 6. Risk/portfolios | Weight validation, variance, VaR, expected shortfall, drawdown, stress loss, educational lesson | Covariance estimators, optimizer report, factor attribution, capacity and sensitivity study, gate decision | Vertical slice |
| 7. Backtesting/crypto/DeFi | Cost-aware accounting, event/fill reconciliation, protocol-risk metadata, research-only boundaries, educational lesson | Event-driven engine, fills, latency, reconciliation, walk-forward study, on-chain provenance, gate decision | Vertical slice |
| 8. Production/publication | Run IDs, configuration hashes, environment snapshot, monitoring alerts, governance templates, educational lesson | End-to-end replay, model/data cards, incident exercises, release manifest, independent reproduction, gate decision | Vertical slice |

## Current evidence

- 94 tests pass on a clean clone.
- Ruff, mypy, and git diff checks pass.
- No live exchange connectivity, private-key handling, order submission, or autonomous execution exists.
- The branch contains 265 commits at the latest assessment, each representing an atomic file or logical change.
- The branch remains research-only and is not evidence of a profitable strategy.

## Remaining promotion sequence

1. Execute the Phase 1 protocol and produce its numerical-error and uncertainty evidence.
2. Complete paired numerical studies for Phase 2 and venue-specific data preparation for Phase 3.
3. Complete derivatives, forecasting, portfolio, backtesting and publication artifacts with data manifests.
4. Obtain independent reproduction for each report before promotion.
5. Record phase-gate decisions; no phase is promoted from documentation alone.
6. Resolve external dependencies such as licensed market data, PDE/calibration references, and independent reviewers.
7. Run risk and reproducibility review before any paper-trading proposal.
