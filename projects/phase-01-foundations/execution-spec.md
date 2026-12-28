# Phase 1 educational artifact — execution specification

## Artifact

`run_demo.py` is a data-free, executable integration example. It imports
reusable functionality from `quantxyz` and prints one JSON document to standard
output. It does not write generated data, figures, or claimed results into the
repository.

## Environment

From the repository root:

```bash
python -m pip install -e .
python projects/phase-01-foundations/run_demo.py > /tmp/quantxyz-phase01.json
python -m json.tool /tmp/quantxyz-phase01.json > /dev/null
```

The demonstration requires Python 3.11+, NumPy, and SciPy as declared by the
repository package metadata.

## Demonstrations

### Monte Carlo

Estimates the known expectation

\[
\mathbb{E}[X^2] = 1, \qquad X \sim \mathcal{N}(0,1),
\]

at increasing sample sizes. The output records the estimate, absolute error,
and plug-in standard error. The output is a single finite simulation and must
not be interpreted as a proof of convergence.

### Bootstrap

Generates a seeded synthetic sample and computes a 95% percentile bootstrap
interval for its mean. The method is explicitly iid; it is not valid by default
for dependent financial time series. Coverage is not asserted by this example,
because coverage requires a repeated-simulation study with a declared design.

### Constrained optimization

Solves the declared long-only quadratic program

\[
\min_{w \geq 0,\;\mathbf{1}^{\top}w=1}
\frac{\lambda}{2}w^{\top}\Sigma w - \mu^{\top}w.
\]

The output includes the weights, objective components, solver iterations, and
constraint diagnostics. The synthetic inputs are not market estimates and do
not establish an investment result.

## Reproducibility check

Run the script twice and compare parsed JSON values:

```bash
python projects/phase-01-foundations/run_demo.py > /tmp/phase01-a.json
python projects/phase-01-foundations/run_demo.py > /tmp/phase01-b.json
cmp /tmp/phase01-a.json /tmp/phase01-b.json
```

The comparison is expected to be byte-identical for the declared seed and
environment. If it is not, record the Python, NumPy, SciPy, and platform
versions before investigating numerical or dependency differences.

## Validation scope

This artifact validates executable integration and deterministic replay only.
It does not replace the repository's unit, property, statistical, or numerical
tests, and it does not produce a market backtest.
