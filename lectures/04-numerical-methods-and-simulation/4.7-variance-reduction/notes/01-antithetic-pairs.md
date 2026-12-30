# 4.7 Antithetic variates

## 1. Intuition and purpose

Antithetic sampling uses negatively related shocks to reduce estimator variance.
It can improve precision for monotone payoffs, but it is not guaranteed to help
for every payoff or nonlinear transformation.

## 2. Prerequisites and diagram

```mermaid
flowchart LR
    A[Z] --> C[Payoff g(Z)]
    B[-Z] --> D[Payoff g(-Z)]
    C --> E[Pair average]
    D --> E
```

## 3. Estimator and assumptions

For symmetric $Z$, both $g(Z)$ and $g(-Z)$ have the same expectation as the
original payoff. The paired estimator is

$$
\widehat\theta_{\mathrm{anti}}=\frac{1}{M}\sum_{i=1}^M
\frac{g(Z_i)+g(-Z_i)}{2}.
$$

Its variance is one quarter of the variance of $g(Z)+g(-Z)$, which is lower
when the covariance of the pair is sufficiently negative.

## 4. Covariance calculation

Let $Y^+=g(Z)$ and $Y^-=g(-Z)$. Then

$$
\operatorname{Var}\left(\frac{Y^++Y^-}{2}\right)
=\frac14\left(\operatorname{Var}(Y^+)+\operatorname{Var}(Y^-)+2\operatorname{Cov}(Y^+,Y^-)\right).
$$

Negative covariance lowers the result.

## 5. Worked numbers

For $g(z)=z$ and $Z\sim N(0,1)$, $Y^+=Z$ and $Y^-=-Z$. Their pair average is
always zero, so the estimator variance is exactly zero for this linear target.

## 6. Pitfalls

Antithetic pairing does not change the target only when the shock distribution
is symmetric and both payoffs use the same parameterization.

## 7. Code bridge

Compare `antithetic_expectation` with plain Monte Carlo using the same seed and
report variance, not just the estimate.
