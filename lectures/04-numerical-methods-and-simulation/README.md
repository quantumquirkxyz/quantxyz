# 04 — Numerical Methods and Simulation

This domain turns mathematical models into finite, testable computations. Every
algorithm is presented with its assumptions, error source, stopping rule, and a
verification against an analytic or manufactured reference.

## Decimal subtracks

| ID | Topic | Difficulty | Prerequisite |
|---|---|---|---|
| 4.1 | Floating-point arithmetic, cancellation, and stability | Foundational | 0.3, 1.1 |
| 4.2 | Bisection, Newton, secant, and Brent root finding | Intermediate | 1.1 |
| 4.3 | Finite differences and quadrature | Intermediate | 1.2, 1.3 |
| 4.4 | Tridiagonal, conjugate-gradient, and sparse linear solvers | Advanced | 1.5, 1.6 |
| 4.5 | Euler–Maruyama, Milstein, and SDE convergence | Advanced | 3.5, 4.1 |
| 4.6 | Monte Carlo integration and confidence intervals | Intermediate | 2.2, 4.1 |
| 4.7 | Antithetic, control-variate, stratified, importance, and quasi-Monte Carlo | Advanced | 4.6 |
| 4.8 | Explicit, implicit, and Crank–Nicolson finite-difference PDE solvers | Research | 1.7, 4.4 |
| 4.9 | Numerical optimization and model calibration | Research | 1.8, 4.2 |

## Artifacts

- [Canonical notebook index](notebooks/README.md)

- [Curriculum map](curriculum-map.yaml)
- [Floating-point and stability note](notes/01-floating-point-stability.md)
- [Root-finding note](notes/02-root-finding.md)
- [SDE convergence note](notes/03-sde-convergence.md)
- [Monte Carlo note](notes/04-monte-carlo-error.md)
- [Worked numerical-methods problem](worked-problems/01-root-quadrature-and-error.md)
- [Assets policy](assets/README.md)
- [References](references.md)

All data in this domain are synthetic or analytic. Numerical agreement with a
reference validates the implementation under declared assumptions; it does not
validate a financial model or imply profitability.

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [4.1 — floating point](4.1-floating-point/)
- [4.2 — root finding](4.2-root-finding/)
- [4.3 — quadrature](4.3-quadrature/)
- [4.4 — linear solvers](4.4-linear-solvers/)
- [4.5 — sde discretization](4.5-sde-discretization/)
- [4.6 — monte carlo](4.6-monte-carlo/)
- [4.7 — variance reduction](4.7-variance-reduction/)
- [4.8 — finite difference pdes](4.8-finite-difference-pdes/)
- [4.9 — calibration](4.9-calibration/)
