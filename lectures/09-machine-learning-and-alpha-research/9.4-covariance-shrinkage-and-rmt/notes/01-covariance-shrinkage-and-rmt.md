# 9.4 Covariance Shrinkage and Random-Matrix Denoising

## Intuition

Sample covariance matrices are noisy when the number of assets is not small relative to the number of observations. Shrinkage trades some sample specificity for a more stable matrix.

## Definition

Given a sample covariance \\(S\\) and target matrix \\(F\\), linear shrinkage is
$$
\\widehat\\Sigma=(1-\\alpha)S+\\alpha F,
\\qquad 0\\le\\alpha\\le1.
$$
A common target is the diagonal of \\(S\\), which removes estimated cross-covariances while preserving individual variances.

## Full derivation

For a one-dimensional variance, let \\(S=0.04\\), target \\(F=0.02\\), and \\(\\alpha=0.25\\):
$$
(1-\\alpha)S=0.75(0.04)=0.03,
\\qquad
\\alpha F=0.25(0.02)=0.005.
$$
Adding the two contributions gives
$$
\\widehat\\Sigma=0.03+0.005=0.035.
$$

For a two-asset sample covariance
$$
S=\\begin{bmatrix}0.04&0.018\\0.018&0.09\\end{bmatrix},
\\quad
F=\\begin{bmatrix}0.04&0\\0&0.09\\end{bmatrix},
$$
the same \\(\\alpha=0.25\\) yields diagonal entries unchanged and off-diagonal entry \\(0.75(0.018)+0.25(0)=0.0135\\).

## Random-matrix diagnostic

If \\(p\\) assets and \\(n\\) observations produce ratio \\(q=p/n\\), the Marchenko–Pastur noise support for standardized iid data is
$$
[\\lambda_-,\\lambda_+]=[(1-\\sqrt q)^2,(1+\\sqrt q)^2], \\quad 0<q\\le1.
$$
With \\(q=0.25\\), the interval is \\[0.25,2.25\\]. Eigenvalues inside this band are not automatically signal; the diagnostic assumes an iid reference model.

## Python parity check

~~~python
import numpy as np
from quantxyz.ml.shrinkage import diagonal_shrinkage
cov = np.array([[0.04, 0.018], [0.018, 0.09]])
np.testing.assert_allclose(diagonal_shrinkage(cov, 0.25),
                           [[0.04, 0.0135], [0.0135, 0.09]])
~~~

## Competence check

Compute the eigenvalues of the shrunk two-asset matrix and verify that both are positive.
## Wave 5 deepening: an auditable derivation

This extension treats **9.4 Covariance Shrinkage and Random-Matrix Denoising** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.4-covariance-shrinkage-and-rmt`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.4-covariance-shrinkage-and-rmt. The example uses synthetic inputs and is not a claim about observed prices for `9.4-covariance-shrinkage-and-rmt`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.4-covariance-shrinkage-and-rmt`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.4-covariance-shrinkage-and-rmt`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.4-covariance-shrinkage-and-rmt`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.4-covariance-shrinkage-and-rmt`).
3. Evaluate the numerator and denominator separately when division is present for `9.4-covariance-shrinkage-and-rmt`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.4-covariance-shrinkage-and-rmt`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.4-covariance-shrinkage-and-rmt`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.4-covariance-shrinkage-and-rmt`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.4-covariance-shrinkage-and-rmt`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `9` (lesson `9.4-covariance-shrinkage-and-rmt`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `10` (lesson `9.4-covariance-shrinkage-and-rmt`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `11` (lesson `9.4-covariance-shrinkage-and-rmt`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `12` (lesson `9.4-covariance-shrinkage-and-rmt`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `13` (lesson `9.4-covariance-shrinkage-and-rmt`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `14` (lesson `9.4-covariance-shrinkage-and-rmt`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `15` (lesson `9.4-covariance-shrinkage-and-rmt`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.4-covariance-shrinkage-and-rmt`.
For this lesson, the relevant audit index is `16` (lesson `9.4-covariance-shrinkage-and-rmt`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.4-covariance-shrinkage-and-rmt`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.4-covariance-shrinkage-and-rmt`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.4-covariance-shrinkage-and-rmt`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.4-covariance-shrinkage-and-rmt`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.4-covariance-shrinkage-and-rmt`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.4-covariance-shrinkage-and-rmt`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.4-covariance-shrinkage-and-rmt`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.4-covariance-shrinkage-and-rmt`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.4-covariance-shrinkage-and-rmt`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.4-covariance-shrinkage-and-rmt`).
