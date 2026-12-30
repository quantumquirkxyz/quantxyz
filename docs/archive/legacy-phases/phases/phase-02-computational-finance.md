# Phase 2 — Computational finance additions

This slice adds three numerical components required by the Phase 2 roadmap:

1. an implicit finite-difference Black–Scholes reference solver;
2. antithetic and control-variate Monte Carlo estimators; and
3. model-agnostic calibration diagnostics.

## Finite-difference pricing

Under the Black–Scholes assumptions, let `x = log(S)`. The European value
solves

$$
V_t + \tfrac12\sigma^2 V_{xx} + (r-q-\tfrac12\sigma^2)V_x-rV=0.
$$

The implementation discretizes `x` uniformly and uses backward Euler time
steps. If `a = σ²/2`, `b = r-q-σ²/2`, and `Δx`, `Δt` are the grid increments,
the interior equation is

$$
(1+Δt(2a/Δx^2+r))V_i^n
-Δt(a/Δx^2-b/(2Δx))V_{i-1}^n
-Δt(a/Δx^2+b/(2Δx))V_{i+1}^n=V_i^{n+1}.
$$

The method is implicit, so it is more tolerant of large time steps than an
explicit scheme, but it still has spatial and temporal discretization error.
The finite domain introduces boundary truncation error. Results must be
compared with the analytical solution while increasing both grid dimensions.

```python
from quantxyz.pde import finite_difference_black_scholes_price

value = finite_difference_black_scholes_price(
    100.0, 100.0, 1.0, 0.05, 0.20, space_steps=240, time_steps=240
)
```

This is a European-vanilla reference solver. It does not price American or
barrier options and does not perform market calibration.

## Variance reduction

For a standard-normal driver `Z`, antithetic sampling pairs `Z` and `-Z`:

$$
\bar Y_i = \frac{f(Z_i)+f(-Z_i)}{2}.
$$

The estimator remains unbiased when both draws have the same distribution.
Its benefit depends on negative covariance between the paired payoffs; it is
not guaranteed for every payoff.

For a control `C` with independently known mean `m_C`, the adjusted sample is

$$
Y_i^* = Y_i - \beta(C_i-m_C), \qquad
\hat\beta = \frac{\widehat{\operatorname{Cov}}(Y,C)}{\widehat{\operatorname{Var}}(C)}.
$$

The known control mean is a hard assumption. Estimating it from the same
sample changes the variance argument and must be documented separately.

## Calibration diagnostics

`calibration_diagnostics(observed, fitted)` reports residual mean, MAE, RMSE,
maximum absolute error, and relative MAE on non-zero observations. These are
fit diagnostics only. They do not prove parameter identifiability, absence of
arbitrage, stability out of sample, or economic value.

## Verification and limitations

The tests verify analytical-vs-finite-difference agreement, deterministic
seeded estimates, control-variate recovery on synthetic data, and exact metric
definitions. A formal promotion still requires grid-convergence tables,
independent reproduction, and calibration on a versioned market-data manifest.
