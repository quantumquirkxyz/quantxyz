# Research question

## Question

How accurately and reproducibly can common quantitative-finance estimators and numerical primitives recover known mathematical quantities under controlled synthetic experiments?

## Null hypothesis

For each estimator or numerical method, observed error is consistent with its declared theoretical convergence and numerical-stability assumptions.

## Alternative hypothesis

At least one method exhibits material error, instability, or undercoverage under a declared parameter regime.

## Mechanism

Finite samples create statistical error. Floating-point arithmetic and ill-conditioned systems create numerical error. Bootstrap intervals can have finite-sample undercoverage. These effects must be measured before the tools are used in financial models.

## Falsification criteria

The project fails its methodological assumptions if:

- fixed seeds do not reproduce outputs;
- convergence behavior contradicts the documented method without explanation;
- confidence intervals materially under-cover known parameters;
- constraints are violated by the optimizer;
- matrix decompositions fail reconstruction within declared tolerance.

## Success criteria

The project is successful when each method has:

- a mathematical definition;
- a declared error metric;
- a synthetic test distribution or matrix family;
- a reproducible experiment;
- documented limitations.
