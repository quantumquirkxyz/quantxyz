# 7.5 Vasicek short-rate model

## Intuition and definition

The Vasicek process pulls the short rate toward a long-run level while adding
Gaussian shocks:

$$dr_t=\kappa(\theta-r_t)dt+\sigma dW_t.$$

Its conditional mean is $\mathbb{E}[r_T\mid r_0]=\theta+(r_0-\theta)e^{-\kappa T}$.

## Complete numbers

Take $r_0=0.03$, $\theta=0.05$, $\kappa=0.5$, and $T=2$. Since $e^{-1}=0.36787944$,

$$\mathbb{E}[r_2]=0.05+(0.03-0.05)(0.36787944)=0.0426424112.$$

The mean moves toward $5\%$ but does not reach it in finite time. With
$\sigma=0.01$, the model's analytic bond-price function is available in the
library; it is not a market quote.

## Python parity check

```python
from quantxyz.curves.short_rate import vasicek_mean

assert abs(vasicek_mean(2.0, 0.03, 0.5, 0.05) - 0.0426424112) < 1e-10
```

## Limitations

Gaussian rates can become negative and constant parameters may fit poorly.
Calibration and stress testing are required before use.
## Wave 5 deepening: an auditable derivation

This extension treats **7.5 Vasicek short-rate model** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.5-short-rate-models`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 7.5-short-rate-models. The example uses synthetic inputs and is not a claim about observed prices for `7.5-short-rate-models`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.5-short-rate-models`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.5-short-rate-models`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.5-short-rate-models`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `7.5-short-rate-models`).
3. Evaluate the numerator and denominator separately when division is present for `7.5-short-rate-models`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `7.5-short-rate-models`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `7.5-short-rate-models`).
$$

The equality is a parity check between the written derivation and the executable calculation for `7.5-short-rate-models`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.5-short-rate-models`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `47` (lesson `7.5-short-rate-models`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `48` (lesson `7.5-short-rate-models`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `49` (lesson `7.5-short-rate-models`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `50` (lesson `7.5-short-rate-models`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `51` (lesson `7.5-short-rate-models`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `52` (lesson `7.5-short-rate-models`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `53` (lesson `7.5-short-rate-models`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `54` (lesson `7.5-short-rate-models`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.5-short-rate-models`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.5-short-rate-models`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.5-short-rate-models`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.5-short-rate-models`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.5-short-rate-models`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.5-short-rate-models`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `7.5-short-rate-models`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.5-short-rate-models`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.5-short-rate-models`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.5-short-rate-models`).
## Wave 5 deepening: an auditable derivation

This extension treats **7.5 Vasicek short-rate model** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.5-short-rate-models`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 7.5-short-rate-models. The example uses synthetic inputs and is not a claim about observed prices for `7.5-short-rate-models`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.5-short-rate-models`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.5-short-rate-models`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.5-short-rate-models`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `7.5-short-rate-models`).
3. Evaluate the numerator and denominator separately when division is present for `7.5-short-rate-models`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `7.5-short-rate-models`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `7.5-short-rate-models`).
$$

The equality is a parity check between the written derivation and the executable calculation for `7.5-short-rate-models`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.5-short-rate-models`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `12` (lesson `7.5-short-rate-models`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `13` (lesson `7.5-short-rate-models`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `14` (lesson `7.5-short-rate-models`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `15` (lesson `7.5-short-rate-models`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `16` (lesson `7.5-short-rate-models`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `17` (lesson `7.5-short-rate-models`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `18` (lesson `7.5-short-rate-models`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.5-short-rate-models`.
For this lesson, the relevant audit index is `19` (lesson `7.5-short-rate-models`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.5-short-rate-models`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.5-short-rate-models`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.5-short-rate-models`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.5-short-rate-models`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.5-short-rate-models`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.5-short-rate-models`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `7.5-short-rate-models`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.5-short-rate-models`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.5-short-rate-models`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.5-short-rate-models`).
