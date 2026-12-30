# Phase 6 portfolio and risk research

This directory contains bounded, synthetic-first studies for covariance
estimation, factor exposure, risk attribution, turnover, liquidity capacity,
and deterministic stress analysis.

## Implemented primitives

- `quantxyz.portfolio.sample_covariance`: unbiased sample covariance.
- `quantxyz.portfolio.diagonal_shrinkage_covariance`: deterministic shrinkage
  toward a constant diagonal target.
- `quantxyz.portfolio.covariance_diagnostics`: eigenvalue, rank, trace, and
  condition diagnostics.
- `quantxyz.portfolio.estimate_factor_exposures`: ordinary least-squares
  factor exposures with an explicit intercept option.
- `quantxyz.portfolio.factor_risk_attribution`: signed factor variance
  contributions plus optional specific variance.
- `quantxyz.portfolio.turnover`: one-way turnover, defined as half the L1
  change in portfolio weights.
- `quantxyz.portfolio.capacity_diagnostics`: notional, ADV participation, and
  estimated liquidation-day diagnostics.
- `quantxyz.portfolio.deterministic_stress_report`: fixed-scenario loss
  calculations with no fitted parameters or random draws.

## Mathematical conventions

For an observation matrix with rows indexed by time and columns by assets, the
sample covariance is

```
Sigma_hat = 1/(T - 1) sum_t (r_t - r_bar)(r_t - r_bar)^T.
```

The shrinkage estimator is

```
Sigma_alpha = (1 - alpha) Sigma_hat + alpha F,
```

where `F` is the mean sample variance multiplied by the identity matrix.
This is a regularization choice, not evidence that shrinkage improves
out-of-sample portfolio performance.

For factor exposure `b` and factor covariance `Sigma_f`, the factor variance
is

```
V_factor = b^T Sigma_f b.
```

The signed contribution assigned to factor `i` is

```
C_i = b_i (Sigma_f b)_i,
```

and the contributions sum to `V_factor`. A negative contribution can occur
when factor correlation offsets another exposure; it must not be silently
clipped.

For a rebalance from `w_old` to `w_new`, one-way turnover is

```
turnover = 0.5 * sum_i |w_new_i - w_old_i|.
```

Capacity diagnostics use the transparent approximation

```
estimated_days_i =
    |w_i| * portfolio_value / (participation_rate * ADV_i).
```

This is not a market-impact model and should not be used as an execution
guarantee.

## Required research extensions

Before promotion beyond a bounded synthetic slice, a study must specify:

1. point-in-time data and the exact covariance estimation window;
2. missing-data and corporate-action handling;
3. a benchmark against at least one alternative estimator;
4. turnover, fees, spread, market impact, and capacity assumptions;
5. factor definitions, factor construction, and residual model;
6. stress scenarios selected before inspecting outcomes;
7. sensitivity to estimation windows and rebalancing frequency;
8. an untouched evaluation period and an independent reproduction.

The current implementation does not establish a profitable strategy, an optimal
estimator, or live-market capacity. It supplies auditable calculations and
tests for subsequent research.
