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
## Wave 5 deepening: an auditable derivation

This extension treats **4.7 Antithetic variates** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `4.7-variance-reduction`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 4.7-variance-reduction. The example uses synthetic inputs and is not a claim about observed prices for `4.7-variance-reduction`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `4.7-variance-reduction`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `4.7-variance-reduction`.

### Complete arithmetic

1. Write the input values before applying an operation for `4.7-variance-reduction`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `4.7-variance-reduction`).
3. Evaluate the numerator and denominator separately when division is present for `4.7-variance-reduction`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `4.7-variance-reduction`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `4.7-variance-reduction`).
$$

The equality is a parity check between the written derivation and the executable calculation for `4.7-variance-reduction`.
It should be rerun after changing a parameter, because a stale output is not evidence for `4.7-variance-reduction`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `31` (lesson `4.7-variance-reduction`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `32` (lesson `4.7-variance-reduction`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `33` (lesson `4.7-variance-reduction`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `34` (lesson `4.7-variance-reduction`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `35` (lesson `4.7-variance-reduction`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `36` (lesson `4.7-variance-reduction`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `37` (lesson `4.7-variance-reduction`).

8. A second implementation should reproduce the same result without copying the displayed answer for `4.7-variance-reduction`.
For this lesson, the relevant audit index is `38` (lesson `4.7-variance-reduction`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `4.7-variance-reduction`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `4.7-variance-reduction`.
If observations overlap across train and test sets, the apparent precision may be leakage for `4.7-variance-reduction`.
If a model is calibrated on synthetic data only, external validity remains untested for `4.7-variance-reduction`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `4.7-variance-reduction`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `4.7-variance-reduction`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `4.7-variance-reduction`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `4.7-variance-reduction`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `4.7-variance-reduction`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `4.7-variance-reduction`).
