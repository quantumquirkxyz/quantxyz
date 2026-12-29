# Phase 1 synthetic numerical study

## Scope and boundary

This study is an executable verification of numerical and statistical
procedures. It uses only generated data and known analytical constructions. It
does not use market data, estimate an investment signal, measure a trading
strategy, or establish profitability.

Run it from the repository root after installing the package:

```bash
python projects/phase-01-foundations/run_experiment.py
```

The command writes `results/phase01-study.json`. The JSON artifact is the
machine-readable source of record; this report explains its assumptions and
interpretation.

## Endpoints and calculations

### Monte Carlo convergence

For independent (X_i\sim N(0,1)), the target is

\[
  \mathbb{E}[X^2]=1,
  \qquad \hat\theta_n=\frac{1}{n}\sum_{i=1}^n X_i^2.
\]

The artifact reports absolute error and

\[
  \widehat{SE}(\hat\theta_n)=\frac{s(X_i^2)}{\sqrt n}.
\]

Five independent seeds are evaluated at four sample sizes. The expected
sampling-error scale is (O(n^{-1/2})), but the finite-seed RMSE is a measured
synthetic diagnostic rather than a guarantee for a future run.

### Bootstrap coverage

Each trial samples 64 iid observations from (N(0.25,1)). A 95% percentile
bootstrap interval for the sample mean is generated from 1,000 resamples. The
coverage estimate is

\[
  \widehat C=\frac{1}{T}\sum_{t=1}^T
  \mathbf{1}\{L_t\le 0.25\le U_t\}.
\]

The result is Monte Carlo uncertainty over (T=300) synthetic datasets; it is
not a claim that percentile intervals have exact 95% coverage. Financial time
series can be dependent, heteroskedastic, heavy-tailed, and nonstationary, so
an iid bootstrap is not automatically appropriate for them.

### Conditioning diagnostics

For (A=\operatorname{diag}(1,\epsilon)), (x=(1,-2)^T), and (b=Ax), the
condition number is (
\kappa_2(A)=1/\epsilon). The study compares relative solution error and
relative residual as (epsilon) decreases. A small residual does not by
itself prove that the recovered solution is insensitive to perturbations.

### Optimization residuals

The convex synthetic program is

\[
\min_{w\ge0,\;\mathbf1^Tw=1}
\frac{\gamma}{2}w^T\Sigma w-\mu^Tw.
\]

The artifact records simplex feasibility, minimum weight, active-set
stationarity, and complementarity residuals. These diagnostics test numerical
feasibility and optimality conditions only; expected returns and covariance are
synthetic constants and have no market interpretation.

## Reproducibility assumptions

- NumPy’s seeded `default_rng` is used for all random draws.
- The configuration, configuration hash, Python version, and platform are
  stored in the JSON artifact.
- Results are deterministic for the same software/dependency environment and
  configuration. Cross-platform bitwise identity is not promised by this
  report because floating-point libraries can differ.
- No external data, network calls, hidden state, or wall-clock timestamps enter
  the calculations.
- The current study uses double-precision floating-point arithmetic.
- The optimization solver assumes a symmetric positive-definite covariance and
  a feasible long-only unit-simplex constraint set.

## Limitations and next gate

This artifact supports the Phase 1 executable-study requirement, but it is not
by itself a formal phase promotion. A gate reviewer should additionally verify
the clean-clone run, inspect the committed JSON, and record the decision in the
governance evidence registry. Future extensions should add tolerance
sensitivity, an independent implementation, and a dependence-aware bootstrap
before applying the methods to financial observations.
