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
4. (w^\t\top\Sigma w=0.6^2(0.01)+0.4^2(0.04)+2(0.6)(0.4)(0.005)=0.0148).
5. (sigma_p=\sqrt{0.0148}\approx0.12166), or (12.166\%) per period.

## Beginner bridge for Portfolio risk mathematics

The lesson on portfolio risk mathematics asks which observable or state variable is being measured.
For portfolio risk mathematics, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of portfolio risk mathematics should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for portfolio risk mathematics] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For portfolio risk mathematics, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for portfolio risk mathematics connected to the research question.

### Numerical bridge

For portfolio risk mathematics, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for portfolio risk mathematics is one unit, while the relative change is $1/10=0.1000$.
For portfolio risk mathematics, this distinction matters whenever scale or units affect interpretation.

For portfolio risk mathematics, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For portfolio risk mathematics, the limiting case is obtained by setting the perturbation to zero.
The expected output for portfolio risk mathematics is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For portfolio risk mathematics, record the sampling frequency and timezone before calculating.
For portfolio risk mathematics, record whether observations are synthetic, historical, or live.
For portfolio risk mathematics, state whether parameters are known, estimated, or calibrated.
For portfolio risk mathematics, state which data were available at the decision timestamp.
For portfolio risk mathematics, declare the currency, unit scale, and annualization convention.
For portfolio risk mathematics, distinguish a conditional model statement from an empirical claim.
For portfolio risk mathematics, write the boundary case that should be true at zero exposure.
For portfolio risk mathematics, write the perturbation whose direction has a known interpretation.
For portfolio risk mathematics, store the configuration and random seed when randomness is used.
For portfolio risk mathematics, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for portfolio risk mathematics | Failure signal | portfolio risk mathematics |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | portfolio risk mathematics |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | portfolio risk mathematics |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | portfolio risk mathematics |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | portfolio risk mathematics |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | portfolio risk mathematics |

### Implementation bridge

For portfolio risk mathematics, connect the equation to the matching function under `src/quantxyz/`.
For portfolio risk mathematics, test one analytical value and one invalid input. For portfolio risk mathematics, compare
the library output with an independently written reference, not a copied expression.
For portfolio risk mathematics, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For portfolio risk mathematics, a plausible result can still fail because the sample was revised after
the decision time. For portfolio risk mathematics, dependence can invalidate an independent-error
formula. For portfolio risk mathematics, omitted fees or constraints can reverse an economic conclusion.
For portfolio risk mathematics, a calibrated parameter can fit the sample while failing out of sample.
For portfolio risk mathematics, synthetic data can verify a code path but cannot prove a market edge.
For portfolio risk mathematics, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For portfolio risk mathematics, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For portfolio risk mathematics, recompute the example after increasing the reference input by 10%.
For portfolio risk mathematics, explain whether the absolute and relative conclusions agree. For
portfolio risk mathematics, add a test for the zero-input boundary and one test for a non-finite value.
For portfolio risk mathematics, finish with one sentence describing what this note does not prove.
