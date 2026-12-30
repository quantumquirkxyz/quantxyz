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

