# 03 — Stochastic Calculus

This domain builds the stochastic-process language required for derivatives, Monte Carlo, and continuous-time finance. The decimal subtracks are dependency ordered.

## Decimal subtracks

| ID | Topic | Difficulty | Prerequisite |
|---|---|---|---|
| 3.1 | Discrete stochastic processes, random walks, and Markov chains | Foundational | 2.2 |
| 3.2 | Discrete martingales, stopping times, and optional stopping | Intermediate | 3.1 |
| 3.3 | Brownian motion, scaling, reflection, and quadratic variation | Intermediate | 3.1 |
| 3.4 | Itô integral, Itô isometry, and martingale representation intuition | Advanced | 3.3 |
| 3.5 | Itô's lemma in one and several dimensions | Advanced | 3.4 |
| 3.6 | SDEs: GBM, OU, CIR, and Vasicek | Advanced | 3.5 |
| 3.7 | Girsanov, risk-neutral measures, and market price of risk | Advanced | 3.6 |
| 3.8 | Fokker–Planck, Kolmogorov backward equations, and Feynman–Kac | Research | 3.6, 3.7 |

The present implementation contains a complete worked GBM/SDE slice in 3.6,
Brownian and OU worked material, and an executed discretization notebook. The
remaining subtracks are explicit curriculum nodes and are expanded only when
their derivations and tests are ready.

## Artifacts

- [GBM derivation and discretization note](notes/01-gbm-euler-milstein.md)
- [Curriculum map](curriculum-map.yaml)
- [Worked problem](worked-problems/01-gbm-discretization-error.md)
- [References](references.md)
- [Practical notebook](notebooks/01-gbm-euler-milstein.ipynb)
- [Assets policy](assets/README.md)

## Competence check

You should be able to derive the exact GBM solution, explain the difference between strong and weak convergence, implement one Euler and one Milstein step, and interpret a log-log error plot without confusing a synthetic convergence experiment with market validation.

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [3.1 — discrete processes](3.1-discrete-processes/)
- [3.2 — discrete martingales](3.2-discrete-martingales/)
- [3.3 — brownian motion](3.3-brownian-motion/)
- [3.4 — ito integral](3.4-ito-integral/)
- [3.5 — ito lemma](3.5-ito-lemma/)
- [3.6 — sdes](3.6-sdes/)
- [3.7 — girsanov](3.7-girsanov/)
- [3.8 — feynman kac](3.8-feynman-kac/)
