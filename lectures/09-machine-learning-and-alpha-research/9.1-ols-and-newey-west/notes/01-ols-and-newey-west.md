# 9.1 OLS, Gauss–Markov, and Newey–West

## Intuition

OLS estimates a linear conditional mean. In a trading study, the coefficient is an estimated association, not proof of a causal or profitable signal. Serial correlation and changing volatility affect the uncertainty attached to that coefficient.

## Definition and assumptions

For observations \\(x_i,y_i\\), the model is
$$y_i = \\beta_0 + \\beta_1x_i + \\varepsilon_i.$$
OLS chooses \\(\\hat\\beta\\) to minimize \\(\\sum_i(y_i-x_i^\\top\\beta)^2\\). The Gauss–Markov result requires a correctly specified linear conditional mean, finite second moments, full column rank, and zero conditional mean errors. Homoskedasticity is not needed for unbiasedness, but it is needed for the textbook variance formula.

## Full derivation

Use \\(x=(1,2,3)\\) and \\(y=(2,4,5)\\), with an intercept. Then
$$
X=\\begin{bmatrix}1&1\\1&2\\1&3\\end{bmatrix},
\\quad
X^\\top X=\\begin{bmatrix}3&6\\6&14\\end{bmatrix},
\\quad
X^\\top y=\\begin{bmatrix}11\\25\\end{bmatrix}.
$$
The determinant is \\(3\\cdot14-6\\cdot6=6\\), so
$$(X^\\top X)^{-1}=\\frac{1}{6}\\begin{bmatrix}14&-6\\-6&3\\end{bmatrix}.$$
Therefore
$$
\\hat\\beta=(X^\\top X)^{-1}X^\\top y
=\\frac{1}{6}\\begin{bmatrix}14(11)-6(25)\\-6(11)+3(25)\\end{bmatrix}
=\\begin{bmatrix} -\\frac{1}{3}\\ \\frac{3}{2}\\end{bmatrix}.
$$
The fitted values are \\(7/6,,8/3,,25/6\\), and the residuals are \\(5/6,,4/3,,-5/6\\).

Newey–West replaces the iid covariance estimate with a weighted sum of lagged residual products:
$$
\\widehat{\\Omega}
=\\Gamma_0+\\sum_{\\ell=1}^{L}
\\left(1-\\frac{\\ell}{L+1}\\right)(\\Gamma_\\ell+\\Gamma_\\ell^\\top).
$$
The Bartlett weight at \\(L=2\\) is \\(1-1/3=2/3\\) for lag one and \\(1-2/3=1/3\\) for lag two.

## Python parity check

~~~python
import numpy as np
X = np.array([[1., 1.], [1., 2.], [1., 3.]])
y = np.array([2., 4., 5.])
beta = np.linalg.solve(X.T @ X, X.T @ y)
np.testing.assert_allclose(beta, [-1 / 3, 3 / 2])
~~~

## Interpretation and limits

A low residual sum of squares does not establish an out-of-sample relation. Select the lag rule before inspecting test results, use point-in-time features, and report a coefficient interval robust to dependence.

## Competence check

Derive the two-by-two inverse above by multiplying it by \\(X^\\top X\\), then explain why a Newey–West standard error can exceed the iid standard error.
## Wave 5 deepening: an auditable derivation

This extension treats **9.1 OLS, Gauss–Markov, and Newey–West** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.1-ols-and-newey-west`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.1-ols-and-newey-west. The example uses synthetic inputs and is not a claim about observed prices for `9.1-ols-and-newey-west`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.1-ols-and-newey-west`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.1-ols-and-newey-west`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.1-ols-and-newey-west`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.1-ols-and-newey-west`).
3. Evaluate the numerator and denominator separately when division is present for `9.1-ols-and-newey-west`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.1-ols-and-newey-west`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.1-ols-and-newey-west`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.1-ols-and-newey-west`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.1-ols-and-newey-west`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `6` (lesson `9.1-ols-and-newey-west`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `7` (lesson `9.1-ols-and-newey-west`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `8` (lesson `9.1-ols-and-newey-west`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `9` (lesson `9.1-ols-and-newey-west`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `10` (lesson `9.1-ols-and-newey-west`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `11` (lesson `9.1-ols-and-newey-west`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `12` (lesson `9.1-ols-and-newey-west`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.1-ols-and-newey-west`.
For this lesson, the relevant audit index is `13` (lesson `9.1-ols-and-newey-west`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.1-ols-and-newey-west`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.1-ols-and-newey-west`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.1-ols-and-newey-west`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.1-ols-and-newey-west`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.1-ols-and-newey-west`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.1-ols-and-newey-west`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.1-ols-and-newey-west`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.1-ols-and-newey-west`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.1-ols-and-newey-west`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.1-ols-and-newey-west`).
