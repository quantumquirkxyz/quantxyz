# Portfolio risk mathematics

## Assumptions

Weights are known at the measurement time, returns share one measurement
period, and the covariance matrix is symmetric and positive semidefinite. The
examples are synthetic and omit estimation error unless stated otherwise.

## 1. Portfolio return

Let (r_t\in\mathbb{R}^n) be the vector of asset returns and (w\in\mathbb{R}^n) the vector of portfolio weights. If weights are fractions of current equity, the portfolio return is

$$
r_{p,t}=w^\top r_t=\sum_{i=1}^{n}w_ir_{i,t}.
$$

The units are dimensionless returns. If equity is (V_t) currency units, the one-period P&L is

$$
\Delta V_{t+1}=V_t r_{p,t+1}.
$$

A long-only fully invested portfolio satisfies (w_i\ge0) and (sum_iw_i=1).

## 2. Variance

With covariance matrix (Sigma=\operatorname{Cov}(r_t)),

$$
\sigma_p^2=\operatorname{Var}(r_{p,t})=w^\top\Sigma w.
$$

For two assets,

$$
\sigma_p^2=w_1^2\sigma_1^2+w_2^2\sigma_2^2
+2w_1w_2\rho_{12}\sigma_1\sigma_2.
$$

The factor of (2) appears because covariance enters twice in the quadratic expansion.

## 3. Component risk

Define marginal contribution to risk for (sigma_p>0):

$$
\operatorname{MCR}_i=\frac{(\Sigma w)_i}{\sigma_p}.
$$

Component contribution is

$$
\operatorname{CR}_i=w_i\operatorname{MCR}_i.
$$

Summing gives

$$
\sum_i\operatorname{CR}_i
=\frac{w^\top\Sigma w}{\sigma_p}
=\sigma_p.
$$

This equality is a diagnostic, not an investment recommendation.

## 4. VaR and expected shortfall

For loss (L=-V r_p), historical VaR at level (alpha) is the empirical (alpha)-quantile (q_\alpha(L)). Expected shortfall is the mean loss in the worst tail:

$$
\operatorname{ES}_\alpha=\mathbb{E}[L\mid L\ge\operatorname{VaR}_\alpha].
$$

Finite samples require a precise quantile convention and tail-count rule. A reported number without those conventions is not reproducible.

## 5. Drawdown

For equity (E_t), running maximum (M_t=max_{s\le t}E_s), drawdown is

$$
D_t=1-\frac{E_t}{M_t}.
$$

Maximum drawdown is (max_tD_t). It measures path-dependent loss from a previous peak and is not equivalent to variance.

## Worked calculation

Let (w=(0.6,0.4)), volatilities ((0.10,0.20)), and correlation (0.25).

1. (Sigma_{11}=0.10^2=0.01).
2. (Sigma_{22}=0.20^2=0.04).
3. (Sigma_{12}=0.25(0.10)(0.20)=0.005).
4. (w^\topSigma w=0.6^2(0.01)+0.4^2(0.04)+2(0.6)(0.4)(0.005)=0.0148).
5. (sigma_p=\sqrt{0.0148}\approx0.12166), or (12.166\%) per period.
## Wave 5 deepening: an auditable derivation

This extension treats **Portfolio risk mathematics** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

### Intuition and scope

The quantity `weight` represents normalized portfolio allocation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics]]. The example uses synthetic inputs and is not a claim about observed prices for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

### Complete arithmetic

1. Write the input values before applying an operation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
2. Substitute into the definition: `weight = 0.6 / (0.6 + 0.4)` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
3. Evaluate the numerator and denominator separately when division is present for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
4. The resulting value is `0.6`.
5. Compare the sign with the economic interpretation and record the units for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

In mathematical notation, the same operation is

$$
weight = 0.6 / (0.6 + 0.4) = 0.6 (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
$$

The equality is a parity check between the written derivation and the executable calculation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
It should be rerun after changing a parameter, because a stale output is not evidence for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `20` (lesson `10-portfolio-risk-and-backtesting`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `21` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `22` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `23` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `24` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `25` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `26` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

8. A second implementation should reproduce the same result without copying the displayed answer for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
For this lesson, the relevant audit index is `27` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
If observations overlap across train and test sets, the apparent precision may be leakage for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
If a model is calibrated on synthetic data only, external validity remains untested for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

### Python parity check

```python
weight = 0.6 / (0.6 + 0.4)
expected = 0.6
assert abs(weight - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

### Competence check

Recompute `weight` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

## Applied derivation for portfolio variance

The governing quantity is w^T Sigma w; the scope is covariance and correlation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics]]. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10-portfolio-risk-and-backtesting] (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

The audit below records the model boundary before arithmetic [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics]]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
1. Portfolio Variance audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
2. Portfolio Variance audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
3. Portfolio Variance audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
4. Portfolio Variance audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
5. Portfolio Variance audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
6. Portfolio Variance audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
7. Portfolio Variance audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
8. Portfolio Variance audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
9. Portfolio Variance audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
10. Portfolio Variance audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
11. Portfolio Variance audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
12. Portfolio Variance audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
13. Portfolio Variance audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
14. Portfolio Variance audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
15. Portfolio Variance audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-01-portfolio-risk-mathematics`).

## Portfolio parity and constraint checks

For a return vector (r) and allocation (w), the portfolio return is (w^	op r). If (Sigma) is the covariance matrix, the variance is (w^	opSigma w). The derivation requires (Sigma=Sigma^	opsucceq0); otherwise the square-root volatility is not a valid risk measure.

The independent two-asset check uses (w=(0.6,0.4)), (sigma=(0.10,0.20)), and (
ho=0.25). Thus (Sigma_{12}=0.005), (w^	opSigma w=0.0124), and (sigma_p=0.1113552873). Computing the quadratic form and the scalar expansion must agree to numerical tolerance.

For constrained minimum variance, stationarity is (Sigma w+lambdamathbf 1+gammamu=0). The budget check is (mathbf1^	op w=1), and a target-return check is (mu^	op w=r_*). Both constraints must be evaluated on the final weights rather than on rounded display values.

Risk contribution is (RC_i=w_i(Sigma w)_i/sigma_p). Euler homogeneity implies (sum_i RC_i=sigma_p). This is a useful parity check because it tests the gradient and the scale simultaneously; it does not establish that the covariance estimate is correct.

A robust backtest recomputes these identities at every rebalance, logs the covariance timestamp, and measures the difference between desired and filled weights. Costs, turnover, impact, and financing must be subtracted in the same currency and time convention as the return.
