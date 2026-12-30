# Domain Study Protocol Matrix

This document turns the conceptual lecture domains into executable research
specifications. It defines operations and evidence without claiming that any
empirical trading edge exists.

## Common protocol

1. Freeze the question, primary endpoint, horizon, sample-selection rules and exclusion rules before inspecting final results.
2. Record code revision, data-manifest identifier, configuration hash, environment snapshot and random seeds.
3. Use synthetic data for unit and numerical checks; use licensed, point-in-time market data for empirical claims.
4. Separate estimator uncertainty, simulation error, discretization error, calibration error, transaction costs and model risk.
5. Report negative, null and failed runs.
6. Require an independent reproduction before a study can be promoted.

## Domain-specific studies

| Domain | Primary question | Controlled operation | Required evidence | External dependency |
|---|---|---|---|---|
| 01–02 | Do numerical and statistical primitives satisfy their declared invariants? | Run fixed-seed simulations, bootstrap repeated samples, perturb matrices with controlled condition numbers, and solve constrained quadratics while recording residuals. | Error-versus-sample-size table, interval procedure, conditioning diagnostic, constraint residuals, clean replay. | Independent reviewer for gate decision. |
| 03–04 | How do discretization schemes differ under a coupled GBM/PDE experiment? | Generate common Brownian increments; compare exact GBM, Euler and Milstein across time steps; report strong path error and weak expectation error separately. | Seed/config manifest, paired error table, analytical reference comparison, tolerance rationale. | Declared numerical reference for PDE/calibration work. |
| 05 | Can a declared event stream be reconstructed without invalid ordering or book states? | Replay synthetic snapshots/deltas with duplicates, gaps, stale quotes and crossed-book cases; assert the documented handling policy. | Event-validation counts, reconstruction replay, cost assumptions and failure examples. | Licensed raw market-data source and venue protocol documentation. |
| 06 | How sensitive are prices and hedge P&L to model and rebalancing assumptions? | Recover implied volatility from synthetic prices; compare analytic and finite-difference Greeks; run one-step hedges under volatility, jump and cost scenarios. | No-arbitrage checks, solver tolerance, Greek error, hedge-error distribution and model card. | Market option chain and discount/dividend curves for empirical calibration. |
| 07–10 | Are forecasting, portfolio and risk decisions evaluated without leakage and under realistic costs? | Freeze targets/features; use chronological or purged splits; solve constrained portfolios; replay fees, slippage, delay and stress scenarios. | Split audit, feature timestamps, constraint checks, stress table, turnover/capacity sensitivity and negative-result record. | Point-in-time data, liquidity/borrow terms and factor definitions. |
| 11 | Does a digital-asset accounting model remain consistent under funding, liquidation and protocol-risk assumptions? | Replay synthetic perpetual, AMM and on-chain events; reconcile positions, cash, reserves and provenance. | Ledger reconciliation, funding/liquidation sensitivity, invariant checks and protocol-risk fields. | Historical venue/on-chain data or clearly labeled synthetic generators. |
| 12–13 | Can another researcher reproduce the stated artifacts and detect operational failure? | Re-run from immutable code/data/config references; inject stale data, missing inputs and risk-limit breaches; execute an end-to-end capstone. | Reproduction log, model/data cards, release manifest, incident timeline and rollback evidence. | Independent environment and publication-venue requirements. |

## Calculation conventions

- For a Monte Carlo mean, report \(\hat\mu=n^{-1}\sum_i X_i\) and \(s/\sqrt{n}\), with sampling assumptions stated.
- For coupled discretization comparisons, use identical Brownian increments and report paired differences; do not call them confidence intervals without a defined sampling procedure.
- For a portfolio, report \(w^\top\Sigma w\), the exact covariance estimator, units and constraints; annualization must state the sampling frequency.
- For a loss sample, define the empirical quantile convention before calculating VaR and expected shortfall.
- For backtests, define cash-flow sign, fill timestamp, signal timestamp, delay, fees and slippage before calculating net returns.

## Promotion rule

A study may be marked complete only when its required evidence exists, the
claim-to-artifact mapping is reviewed, and an independent reproduction succeeds.
Documentation alone upgrades educational coverage; it does not create market
evidence.
