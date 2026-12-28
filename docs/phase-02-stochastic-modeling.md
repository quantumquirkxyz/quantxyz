# Phase 2 — Stochastic Modeling Vertical Slice

This slice introduces reproducible simulation of two foundational continuous-time
processes:

- standard Brownian motion, with independent Gaussian increments;
- geometric Brownian motion (GBM), the positive process satisfying
  \(dS_t = \mu S_t\,dt + \sigma S_t\,dW_t\).

## Scope and assumptions

The simulators use an equally spaced grid. Brownian motion is exact at the grid
points because each increment is sampled as \(\sqrt{\Delta t}Z\), where
\(Z\sim N(0,1)\). GBM uses the exact lognormal transition on that grid. Neither
model is evidence of a market property: drift, volatility, and the independent
Gaussian innovation assumption are explicit modeling choices.

## Usage

```python
from quantxyz.stochastic import brownian_motion, geometric_brownian_motion

times, brownian_paths = brownian_motion(
    n_steps=252, horizon=1.0, n_paths=100, seed=42
)
times, gbm_paths = geometric_brownian_motion(
    initial_value=100.0,
    drift=0.05,
    volatility=0.20,
    n_steps=252,
    horizon=1.0,
    n_paths=100,
    seed=42,
)
```

Both functions return `(times, paths)`, with paths shaped
`(n_steps + 1, n_paths)`. Passing the same seed and parameters reproduces the
same arrays. For larger simulations, callers may pass a `numpy.random.Generator`
instead of a seed.

## Validation

The related tests verify deterministic replay, increment and terminal variance
for Brownian motion, GBM positivity, and the analytical GBM terminal mean and
variance:

\[
E[S_T] = S_0e^{\mu T},\qquad
\operatorname{Var}(S_T)=S_0^2e^{2\mu T}(e^{\sigma^2T}-1).
\]

This is a methodological vertical slice. Calibration, martingale tests under a
chosen measure, SDE discretization comparisons, and Monte Carlo pricing belong
to subsequent Phase 2 work items.
