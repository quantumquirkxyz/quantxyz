# Track 06 — Derivatives and Volatility

Track 06 extends Track 05 from a single closed-form model to the instruments,
numerical methods, and volatility objects used in a derivatives research
workflow. Each decimal sub-track has its own note, worked problem, notebook,
and asset policy. The progression is mathematical: payoff algebra precedes
trees, the BSM PDE precedes Greeks, and implied volatility precedes surfaces.

## Sub-tracks

| ID | Topic | Level |
|---|---|---|
| 6.1 | Payoffs, discounting, parity, and no-arbitrage bounds | Foundational |
| 6.2 | Binomial trees and risk-neutral pricing | Intermediate |
| 6.3 | BSM PDE with and without dividend yield | Advanced |
| 6.4 | Risk-neutral expectation and heat-equation intuition | Advanced |
| 6.5 | Greeks and hedging intuition | Advanced |
| 6.6 | Discrete delta hedging error | Advanced |
| 6.7 | Implied-volatility inversion | Advanced |
| 6.8 | Volatility surfaces, SVI, and diagnostics | Research |
| 6.9 | Path-dependent and American options | Research |
| 6.10 | Stochastic volatility and jumps | Research |

## Contract

Every notebook uses deterministic synthetic inputs, imports implementation code
from `src/quantxyz`, shows the formula before the computation, saves a plot,
and asserts a numerical identity. The notes distinguish theorem, model
assumption, numerical approximation, and research limitation. No material here
is a claim of profitability or a substitute for market-data validation.

## Start here

Read [6.1 payoffs and bounds](6.1-payoffs-and-bounds/notes/01-payoffs-and-bounds.md),
then work through [6.2 binomial pricing](6.2-binomial-trees/notes/01-crr-tree.md).
Track 05 remains the prerequisite for the replication derivation and the
implementation conventions.

Canonical notebook discovery: [notebooks/README.md](notebooks/README.md).

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [6.1 — payoffs and bounds](6.1-payoffs-and-bounds/)
- [6.2 — binomial trees](6.2-binomial-trees/)
- [6.3 — bsm pde](6.3-bsm-pde/)
- [6.4 — risk neutral expectation](6.4-risk-neutral-expectation/)
- [6.5 — greeks and hedging](6.5-greeks-and-hedging/)
- [6.6 — discrete hedging](6.6-discrete-hedging/)
- [6.7 — implied volatility](6.7-implied-volatility/)
- [6.8 — volatility surfaces](6.8-volatility-surfaces/)
- [6.9 — exotic and american](6.9-exotic-and-american/)
- [6.10 — stochastic volatility and jumps](6.10-stochastic-volatility-and-jumps/)
