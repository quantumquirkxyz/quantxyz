# Phase 2 — Stochastic Processes and Computational Finance

## Geometric Brownian motion

Under the physical-measure model

[
dS_t=mu S_t,dt+sigma S_t,dW_t,
]

Itô's lemma applied to (log S_t) gives

[
S_t=S_0expleft((mu-	frac12sigma^2)t+sigma W_t
ight).
]

The (-
rac12sigma^2) term is an Itô correction. Omitting it produces the wrong expectation and is a common implementation error.

## Euler–Maruyama and Milstein

For a time step (Delta t) and (Z_ksim N(0,1)),

[
S_{k+1}^{Euler}=S_k+mu S_kDelta t+sigma S_ksqrt{Delta t}Z_k.
]

For GBM, the Milstein update is

[
S_{k+1}^{Milstein}=S_k+mu S_kDelta t+sigma S_kDelta W_k+
	frac12sigma^2S_k((Delta W_k)^2-Delta t).
]

Euler and Milstein are discretizations of the same SDE; neither is automatically a better model. Milstein generally improves strong convergence for sufficiently regular coefficients, but the improvement must be measured under a declared coupling and error metric.

## Error decomposition

A pricing experiment should distinguish:

- Monte Carlo error from finite paths;
- discretization bias from finite (Delta t);
- parameter/calibration error;
- implementation error;
- reference-model error.

Comparing two schemes with independent random numbers mixes path noise with discretization differences. For a fair study, use the same Brownian increments at each refinement level and report the paired difference.

## Competence check

Derive (E[S_t]=S_0e^{mu t}) from the exact solution. Then explain why the median and the mean differ when (sigma>0).
