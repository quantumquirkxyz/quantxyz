# Phase Study Protocol Matrix

This document turns the roadmap into executable research specifications. It intentionally defines operations and evidence without claiming that any empirical edge exists.

## Common protocol

1. Freeze the question, primary endpoint, horizon, sample-selection rules and exclusion rules before inspecting the final test results.
2. Record code revision, data-manifest identifier, configuration hash, environment snapshot and random seeds.
3. Use synthetic data for unit and numerical checks; use licensed, point-in-time market data for empirical claims.
4. Separate estimator uncertainty, simulation error, discretization error, calibration error, transaction costs and model risk.
5. Report negative, null and failed runs.
6. Require an independent reproduction before a phase can be promoted.

## Phase-specific studies

| Phase | Primary question | Controlled operation | Required evidence | External dependency |
|---|---|---|---|---|
| 1 | Do numerical/statistical primitives behave according to their declared invariants? | Run fixed-seed Monte Carlo at increasing (n), bootstrap repeated samples, perturb matrices with controlled condition numbers, and solve constrained quadratics while recording residuals. | Error-vs-(n) table, interval procedure, conditioning diagnostic, constraint residuals, clean replay. | Independent reviewer for gate decision. |
| 2 | How do discretization schemes differ under a coupled GBM experiment? | Generate common Brownian increments; compare exact GBM, Euler and Milstein over several (Delta t); report strong path error and weak expectation error separately. Do not mix independent-path noise with scheme bias. | Seed/config manifest, paired error table, analytical reference comparison, tolerance rationale, calibration limitations. | A declared numerical reference for PDE/calibration work. |
| 3 | Can a declared event stream be reconstructed without invalid ordering or book states? | Replay synthetic snapshots/deltas with duplicates, gaps, stale quotes and crossed-book cases; assert the documented handling policy and compute spread, imbalance and microprice. | Event validation counts, reconstruction replay, licensed venue manifest, cost assumptions, failure examples. | Licensed raw market-data source and venue-specific protocol documentation. |
| 4 | How sensitive are prices and hedge P&L to model and rebalancing assumptions? | Recover implied volatility from synthetic model prices; compare analytic and finite-difference Greeks; run one-step hedges under declared volatility, jump and cost scenarios. | No-arbitrage checks, solver tolerance, Greek error, hedge-error distribution, model card. | Market option chain and discount/dividend curves for empirical calibration. |
| 5 | Does a leakage-safe forecast outperform its declared benchmark after costs on untouched data? | Freeze target/features; use chronological or purged splits; train only on past data; compare with a simple benchmark and predeclared metrics. | Split audit, feature timestamps, candidate count, confidence/uncertainty analysis, cost and turnover sensitivity, negative-result record. | Point-in-time data with revision history and a predeclared test period. |
| 6 | How stable are risk and portfolio decisions under estimation choices and stress? | Re-estimate covariance under alternative windows/estimators; solve the same constrained problem; apply deterministic stress scenarios and report turnover, concentration and tail risk. | Constraint checks, gross/net risk, VaR/ES convention, stress table, sensitivity report, capacity assumptions. | Portfolio universe data, liquidity/borrow terms and factor definitions. |
| 7 | Does an event-driven accounting model remain internally consistent under realistic execution assumptions? | Replay orders/fills with delays, partial fills, rejects, fees and funding; reconcile positions and cash; run walk-forward evaluation with explicit cost and capacity models. | Ledger reconciliation, fill-rate assumptions, latency/cost sensitivity, walk-forward manifest, protocol-risk fields. | Historical order/fill data or a clearly labeled synthetic execution generator; no live credentials. |
| 8 | Can another researcher reproduce the stated artifacts and detect operational failure? | Re-run from immutable code/data/config references; inject stale data, missing inputs and risk-limit breaches into monitoring exercises. | Reproduction log, model/data cards, release manifest, incident timeline, rollback/containment evidence. | Independent environment and reviewer; publication venue requirements where applicable. |

## Calculation conventions

- For a Monte Carlo mean, report (hatmu=n^{-1}sum_iX_i) and (s/sqrt n), with the sampling assumptions stated.
- For a coupled discretization comparison, use identical Brownian increments and report paired differences (E[|S_T^{scheme}-S_T^{exact}|]); do not call this a confidence interval unless a sampling procedure is defined.
- For a portfolio, report (w^	opSigma w), the exact covariance estimator, units and constraints; annualization must state the factor and sampling frequency.
- For a loss sample, define the empirical quantile convention before calculating VaR and expected shortfall.
- For backtests, define the cash-flow sign, fill timestamp, signal timestamp, delay, fees and slippage before calculating net returns.

## Promotion rule

A study may be marked complete only when its required evidence exists, the claim-to-artifact mapping is reviewed, and an independent reproduction succeeds. Documentation alone upgrades educational coverage; it does not create market evidence.
