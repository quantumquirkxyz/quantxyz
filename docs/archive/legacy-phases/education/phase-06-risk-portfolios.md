# Phase 6 — Risk and Portfolio Construction

## Portfolio variance

For weights (w) and covariance matrix (Sigma),

[
sigma_p^2=w^	\top\Sigma w.
]

The calculation is only as meaningful as the estimator, horizon, units and treatment of missing or asynchronous returns. A covariance matrix estimated from a short sample may be ill-conditioned and should not be presented as precise.

## Historical VaR and expected shortfall

For loss observations (L_1,ldots,L_n), empirical VaR at level (alpha) is a specified quantile of the loss sample. Expected shortfall is the conditional mean of losses in the tail beyond that quantile, with a declared finite-sample convention. Different quantile definitions can produce different values; the implementation must name its convention.

## Drawdown and stress

For cumulative wealth (V_t), the running peak is (P_t=max_{ule t}V_u), drawdown is (D_t=1-V_t/P_t), and maximum drawdown is (max_tD_t). Stress tests are scenario calculations, not probability forecasts. They should report the scenario, shocked inputs, revaluation method and aggregation assumptions.

## Constrained portfolios

A portfolio report must state leverage, long/short, turnover, concentration, liquidity and exposure constraints. Gross return is insufficient: show net return after explicit costs and report sensitivity to covariance and expected-return estimates.

## Competence check

Explain why expected shortfall can increase even when VaR is unchanged. Give a tail-shape example.
