# Foundations numerical study protocol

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

## Estimands and measurement

Each endpoint has a declared estimand. Reconstruction error is the norm of the
difference between the computed factorization and the original matrix,
normalized by the matrix norm. Monte Carlo error is the root mean-square
difference from a known analytic value across independent replications.
Bootstrap coverage is the fraction of intervals containing the known fixture
parameter. Constraint violation is the maximum positive residual after solving
the stated optimization problem. Reproducibility is byte equality for the
canonical report and equality within tolerance for floating-point metrics.

The study therefore separates numerical error from statistical uncertainty:
increasing the sample size can reduce Monte Carlo variance, but it cannot fix a
biased discretization or an incorrectly specified objective.

## Execution and provenance

Run the study from the repository root with the relevant project tests and
record the Git revision, Python version, dependency lock state, operating
system, seed list, and configuration hash. Every output table must identify
the regime, sample size, estimator, and tolerance. Raw data is not required;
the synthetic fixtures are generated from the protocol and are regenerated at
runtime.

## Acceptance and falsification

An endpoint is accepted only when its invariant checks pass for every declared
seed and when the result is stable under the documented tolerance sensitivity.
The protocol is falsified, rather than repaired, when an ill-conditioned
fixture causes unexplained divergence, an infeasible constraint is reported as
feasible, bootstrap coverage is materially below its nominal level, or two
identical seeded runs produce different artifacts. Any post hoc change to an
endpoint, regime, or threshold requires a new protocol version.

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
