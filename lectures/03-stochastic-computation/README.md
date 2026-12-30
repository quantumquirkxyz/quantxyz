# Track T03 — Stochastic Computation

This track connects probability to simulation and numerical finance. It introduces Brownian motion, geometric Brownian motion, Euler–Maruyama, Milstein, strong/weak error, and a variance-reduction example.

## Learning sequence

1. **Brownian increments** — simulate (\Delta W\sim N(0,\Delta t)).
2. **Geometric Brownian motion** — derive the exact solution with Itô's formula.
3. **Discretization** — implement Euler–Maruyama and Milstein step by step.
4. **Convergence** — measure path error as the time step changes.
5. **Variance reduction** — use antithetic paths without changing the target expectation.

## Artifacts

- [Theory note: GBM and numerical discretization](notes/01-gbm-euler-milstein.md)
- [Curriculum map](curriculum-map.yaml)
- [Worked problem](worked-problems/01-gbm-discretization-error.md)
- [References](references.md)
- [Practical notebook](notebooks/01-gbm-euler-milstein.ipynb)
- [Assets policy](assets/README.md)

## Competence check

You should be able to derive the exact GBM solution, explain the difference between strong and weak convergence, implement one Euler and one Milstein step, and interpret a log-log error plot without confusing a synthetic convergence experiment with market validation.
