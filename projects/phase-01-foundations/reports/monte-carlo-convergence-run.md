# Phase 1 Monte Carlo convergence run

This is a recorded execution of `projects/phase-01-foundations/notebooks/monte_carlo_convergence.py`. It estimates the mean of synthetic (N(0,1)) draws. It is an educational numerical check, not market evidence.

## Execution metadata

| Field | Value |
|---|---|
| Command | `python projects/phase-01-foundations/notebooks/monte_carlo_convergence.py` |
| Python | 3.12.16 |
| NumPy | 2.6.0 |
| Platform | Linux 6.18.64 x86_64 |
| Seed | 20261228 |
| Population mean | 0 |
| Population standard deviation | 1 |

## Recorded output

| (n) | Estimate | Standard error (s/sqrt n) | Absolute error |
|---:|---:|---:|---:|
| 100 | -0.12891891 | 0.09148303 | 0.12891891 |
| 400 | 0.02354074 | 0.04849575 | 0.02354074 |
| 1,600 | 0.03064072 | 0.02477726 | 0.03064072 |
| 6,400 | -0.00457032 | 0.01240066 | 0.00457032 |
| 25,600 | 0.00364032 | 0.00623117 | 0.00364032 |

The standard error decreases on the expected (n^{-1/2}) scale approximately, but the finite sequence is noisy. This single run neither proves a confidence-interval coverage property nor establishes a market result. A formal Phase 1 gate still requires the broader preregistered study, independent replay and the remaining diagnostics.
