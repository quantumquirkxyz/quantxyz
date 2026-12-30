# Phase 1 — Mathematical and probabilistic foundations

## Objective

Build and validate the mathematical and statistical primitives required by later stochastic, pricing, forecasting, and risk modules.

This is a data-free educational and methodological project. It does not claim a trading edge.

## Scope

- stable linear algebra diagnostics;
- empirical estimators and quantiles;
- bootstrap uncertainty;
- Monte Carlo convergence;
- constrained quadratic optimization;
- reproducibility under explicit seeds.

## Deliverables

| Artifact | Purpose |
|---|---|
| research-question.md | Falsifiable methodological question |
| protocol.md | Frozen experiment design |
| notebooks/ | Derivations and visual explanations |
| src/ | Reusable implementations |
| tests/ | Invariants, limiting cases, and failure tests |
| reports/ | Numerical error and uncertainty report |

## Acceptance criteria

- All experiments use deterministic seeds.
- Numerical and statistical errors are reported separately.
- Tests cover reconstruction, invariants, convergence, and invalid inputs.
- Reusable logic lives in src/quantxyz, not only in notebooks.
- Results are reproducible from a clean environment.
- No synthetic result is described as market evidence.
