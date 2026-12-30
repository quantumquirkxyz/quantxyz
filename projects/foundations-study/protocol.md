# Phase 1 experiment protocol

## Status

Preregistered methodological study.

## Primary endpoints

1. Reconstruction error for matrix factorizations.
2. Monte Carlo root-mean-square error as sample size increases.
3. Bootstrap confidence-interval coverage on known distributions.
4. Constraint violation for quadratic optimization.
5. Reproducibility of outputs under identical seeds.

## Experimental design

Use synthetic inputs with fixed seeds and several controlled regimes:

- well-conditioned and ill-conditioned matrices;
- Gaussian and heavy-tailed samples;
- sample sizes increasing geometrically;
- positive-definite covariance matrices with varying condition numbers;
- feasible and infeasible optimization constraints.

No real market data or trading performance is evaluated.

## Required controls

- analytical or high-precision reference values;
- naive estimator baseline;
- multiple random seeds for robustness;
- tolerance sensitivity;
- explicit failure tests for invalid inputs.

## Required outputs

- structured metrics;
- convergence tables;
- confidence-interval coverage table;
- conditioning diagnostics;
- optimization feasibility report;
- limitations and unresolved numerical issues.

## Change control

Changing primary endpoints, synthetic regimes, or acceptance thresholds requires a new protocol version and a governance decision-log entry.
