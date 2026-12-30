# 13.3 Capstone contract: leakage-safe factors and risk parity

## Intuition and definition

The pipeline must freeze a point-in-time universe, create features using only
past observations, estimate covariance on the training window, then solve the
portfolio problem. Equal risk contribution asks for $w_i(\Sigma w)_i$ to be
equal across assets.

## Complete numbers

With two uncorrelated assets and volatilities $10\%$ and $20\%$, inverse-vol
weights are proportional to $(10,5)$. Normalize: total $15$, so
$w_1=10/15=2/3$ and $w_2=5/15=1/3$. Each contribution is
$w_i^2\sigma_i^2$: $(2/3)^2(0.1)^2=0.00444444$ and
$(1/3)^2(0.2)^2=0.00444444$.

## Python parity check

```python
import numpy as np

w = np.array([2 / 3, 1 / 3])
sigma = np.array([0.10, 0.20])
assert np.allclose(w * w * sigma * sigma, [4 / 900, 4 / 900])
```

## Limitations

Estimated covariance is noisy and regime-dependent. A clean split, turnover,
capacity, multiple-testing controls, and post-publication replay are required.
## Wave 5 deepening: an auditable derivation

This extension treats **13.3 Capstone contract: leakage-safe factors and risk parity** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.3-factor-risk-parity-pipeline`.

### Intuition and scope

The quantity `loss` represents parametric one-tail loss estimate. The example uses synthetic inputs and is not a claim about observed prices for `13.3-factor-risk-parity-pipeline`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.3-factor-risk-parity-pipeline`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.3-factor-risk-parity-pipeline`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.3-factor-risk-parity-pipeline`.
2. Substitute into the definition: `loss = 100.0 * 0.02 * 1.65` (lesson `13.3-factor-risk-parity-pipeline`).
3. Evaluate the numerator and denominator separately when division is present for `13.3-factor-risk-parity-pipeline`.
4. The resulting value is `3.3`.
5. Compare the sign with the economic interpretation and record the units for `13.3-factor-risk-parity-pipeline`.

In mathematical notation, the same operation is

$$
loss = 100.0 * 0.02 * 1.65 = 3.3 (lesson `13.3-factor-risk-parity-pipeline`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.3-factor-risk-parity-pipeline`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.3-factor-risk-parity-pipeline`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `64` (lesson `13.3-factor-risk-parity-pipeline`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `65` (lesson `13.3-factor-risk-parity-pipeline`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `66` (lesson `13.3-factor-risk-parity-pipeline`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `67` (lesson `13.3-factor-risk-parity-pipeline`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `68` (lesson `13.3-factor-risk-parity-pipeline`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `69` (lesson `13.3-factor-risk-parity-pipeline`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `70` (lesson `13.3-factor-risk-parity-pipeline`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `71`.

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.3-factor-risk-parity-pipeline`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.3-factor-risk-parity-pipeline`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.3-factor-risk-parity-pipeline`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.3-factor-risk-parity-pipeline`.

### Python parity check

```python
loss = 100.0 * 0.02 * 1.65
expected = 3.3
assert abs(loss - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.3-factor-risk-parity-pipeline`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.3-factor-risk-parity-pipeline`).

### Competence check

Recompute `loss` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.3-factor-risk-parity-pipeline`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.3-factor-risk-parity-pipeline`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.3-factor-risk-parity-pipeline`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.3-factor-risk-parity-pipeline`).
## Wave 5 deepening: an auditable derivation

This extension treats **13.3 Capstone contract: leakage-safe factors and risk parity** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.3-factor-risk-parity-pipeline`.

### Intuition and scope

The quantity `loss` represents parametric one-tail loss estimate. The example uses synthetic inputs and is not a claim about observed prices for `13.3-factor-risk-parity-pipeline`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.3-factor-risk-parity-pipeline`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.3-factor-risk-parity-pipeline`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.3-factor-risk-parity-pipeline`.
2. Substitute into the definition: `loss = 100.0 * 0.02 * 1.65` (lesson `13.3-factor-risk-parity-pipeline`).
3. Evaluate the numerator and denominator separately when division is present for `13.3-factor-risk-parity-pipeline`.
4. The resulting value is `3.3`.
5. Compare the sign with the economic interpretation and record the units for `13.3-factor-risk-parity-pipeline`.

In mathematical notation, the same operation is

$$
loss = 100.0 * 0.02 * 1.65 = 3.3 (lesson `13.3-factor-risk-parity-pipeline`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.3-factor-risk-parity-pipeline`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.3-factor-risk-parity-pipeline`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `31` (lesson `13.3-factor-risk-parity-pipeline`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `32` (lesson `13.3-factor-risk-parity-pipeline`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `33` (lesson `13.3-factor-risk-parity-pipeline`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `34` (lesson `13.3-factor-risk-parity-pipeline`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `35` (lesson `13.3-factor-risk-parity-pipeline`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `36` (lesson `13.3-factor-risk-parity-pipeline`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `37` (lesson `13.3-factor-risk-parity-pipeline`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13.3-factor-risk-parity-pipeline`.
For this lesson, the relevant audit index is `38` (lesson `13.3-factor-risk-parity-pipeline`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.3-factor-risk-parity-pipeline`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.3-factor-risk-parity-pipeline`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.3-factor-risk-parity-pipeline`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.3-factor-risk-parity-pipeline`.

### Python parity check

```python
loss = 100.0 * 0.02 * 1.65
expected = 3.3
assert abs(loss - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.3-factor-risk-parity-pipeline`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.3-factor-risk-parity-pipeline`).

### Competence check

Recompute `loss` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.3-factor-risk-parity-pipeline`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.3-factor-risk-parity-pipeline`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.3-factor-risk-parity-pipeline`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.3-factor-risk-parity-pipeline`).
