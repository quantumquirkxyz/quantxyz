# Code architecture in quantxyz

Quantxyz follows a dependency ladder rather than a notebook-first design.

~~~mermaid
flowchart TD
    N[numerics and math] --> P[pricing and curves]
    P --> R[risk greeks econometrics]
    R --> E[execution backtesting crypto]
    E --> X[experiments and capstones]
    X --> D[docs notebooks projects]
~~~

## Guided code tour

1. math and numerics contain finite differences, quadrature, and linear solves.
2. pricing and curves express formulas without I/O.
3. instruments store payoff conventions as immutable objects.
4. backtesting accounts for orders, fills, positions, and costs.
5. data engineering protects timestamps, manifests, and replay.
6. experiments and capstones define bounded research protocols.

This lets a learner replace one layer while keeping the others fixed. A fitted
discount curve can replace a flat curve without rewriting the bond payoff or
portfolio ledger.

Prefer functions with explicit inputs, no hidden global state, validated domain,
and documented units. A seed belongs in an experiment protocol, not in a
library function that silently changes every caller's randomness.

## Competence check

Trace one notebook from its first production import to the first pure function.
Name its limiting case and write one test for that case.
