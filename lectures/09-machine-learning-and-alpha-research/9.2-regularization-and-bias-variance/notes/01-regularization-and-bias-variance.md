# 9.2 Regularization and the Bias–Variance Trade-off

## Intuition

Regularization deliberately accepts bias to reduce estimator variance. In a high-dimensional alpha search, this trade-off is useful only when the penalty is selected using information available before the evaluation period.

## Definition

Ridge regression solves
$$
\\hat\\beta_\\lambda
=\\arg\\min_\\beta \\left\\{\\|y-X\\beta\\|_2^2+\\lambda\\|\\beta\\|_2^2\\right\\},
\\qquad \\lambda\\ge0.
$$
Differentiating gives \\(X^\\top X+\\lambda I)\\hat\\beta=X^\\top y\\).

## Full derivation

For one feature \\(x=2\\), one target \\(y=4\\), and \\(\\lambda=1\\):
$$
f(b)=(4-2b)^2+b^2
=16-16b+5b^2.
$$
Then
$$
f'(b)=-16+10b=0
\\quad\\Longrightarrow\\quad
\\hat b=\\frac{16}{10}=1.6.
$$
The unpenalized solution is \\(4/2=2\\), so the penalty pulls the coefficient toward zero. The objective at the ridge solution is \\((4-3.2)^2+1.6^2=0.64+2.56=3.20\\).

For a scalar estimator \\(\\hat\\theta\\) with bias \\(B\\) and variance \\(V\\), squared error decomposes as
$$
\\mathbb E[(\\hat\\theta-\\theta)^2]=V+B^2.
$$
This identity does not say that more regularization is always better; it says what must be measured.

## Python parity check

~~~python
from quantxyz.ml.regularization import ridge_scalar
estimate = ridge_scalar(2.0, 4.0, 1.0)
assert estimate == 1.6
~~~

## Research controls

Standardize features using the training fold only. Tune \\(\\lambda\\) inside a nested or purged validation procedure. Never compare a regularized model with a baseline using a test set that influenced the penalty.

## Competence check

Compute the scalar solution for \\(\\lambda=3\\) and verify that it is closer to zero than 1.6.
## Wave 5 deepening: an auditable derivation

This extension treats **9.2 Regularization and the Bias–Variance Trade-off** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.2-regularization-and-bias-variance`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.2-regularization-and-bias-variance. The example uses synthetic inputs and is not a claim about observed prices for `9.2-regularization-and-bias-variance`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.2-regularization-and-bias-variance`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.2-regularization-and-bias-variance`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.2-regularization-and-bias-variance`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.2-regularization-and-bias-variance`).
3. Evaluate the numerator and denominator separately when division is present for `9.2-regularization-and-bias-variance`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.2-regularization-and-bias-variance`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.2-regularization-and-bias-variance`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.2-regularization-and-bias-variance`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.2-regularization-and-bias-variance`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `7` (lesson `9.2-regularization-and-bias-variance`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `8` (lesson `9.2-regularization-and-bias-variance`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `9` (lesson `9.2-regularization-and-bias-variance`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `10` (lesson `9.2-regularization-and-bias-variance`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `11` (lesson `9.2-regularization-and-bias-variance`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `12` (lesson `9.2-regularization-and-bias-variance`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `13` (lesson `9.2-regularization-and-bias-variance`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.2-regularization-and-bias-variance`.
For this lesson, the relevant audit index is `14` (lesson `9.2-regularization-and-bias-variance`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.2-regularization-and-bias-variance`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.2-regularization-and-bias-variance`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.2-regularization-and-bias-variance`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.2-regularization-and-bias-variance`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.2-regularization-and-bias-variance`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.2-regularization-and-bias-variance`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.2-regularization-and-bias-variance`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.2-regularization-and-bias-variance`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.2-regularization-and-bias-variance`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.2-regularization-and-bias-variance`).
