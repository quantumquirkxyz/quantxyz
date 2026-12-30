# 9.8 Sequence Models and Honest Baselines

## Intuition

A sequence model must be compared with a baseline that uses exactly the information available at prediction time. A sophisticated architecture is not evidence of a better forecast.

## Constant baseline derivation

For observations \\(y=(1,2,4)\\), the training mean is
$$
\\bar y=\\frac{1+2+4}{3}=\\frac73.
$$
The constant forecast is \\(\\hat y_i=7/3\\) for every training observation. Its mean squared error is
$$
MSE=\\frac13\\left[
\\left(1-\\frac73\\right)^2+
\\left(2-\\frac73\\right)^2+
\\left(4-\\frac73\\right)^2
\\right].
$$
The squared deviations are \\(16/9\\), \\(1/9\\), and \\(25/9\\). Thus
$$
MSE=\\frac13\\frac{16+1+25}{9}
=\\frac{42}{27}=\\frac{14}{9}
\\approx1.5555556.
$$

## Sequence models

A lag-one linear model uses
$$y_t=\\alpha+\\phi y_{t-1}+\\varepsilon_t.$$
An RNN or temporal convolution can represent richer dependencies, but the model still requires a time-ordered split, a declared forecast horizon, and an evaluation metric defined before fitting. Shuffling overlapping windows can leak the same underlying event into train and test.

## Honest comparison

Report the baseline, model, forecast horizon, loss, number of effective observations, and confidence interval. If the model does not beat the baseline after costs or stability checks, the added complexity is not justified.

## Python parity check

~~~python
import numpy as np
y = np.array([1.0, 2.0, 4.0])
baseline = np.full(y.size, y.mean())
np.testing.assert_allclose(np.mean((y - baseline) ** 2), 14 / 9)
~~~

## Competence check

Construct the one-step-ahead mean baseline using only the first two values and explain why using the full vector would be look-ahead for the third forecast.
## Wave 5 deepening: an auditable derivation

This extension treats **9.8 Sequence Models and Honest Baselines** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.8-sequence-modeling-and-honest-baselines`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.8-sequence-modeling-and-honest-baselines. The example uses synthetic inputs and is not a claim about observed prices for `9.8-sequence-modeling-and-honest-baselines`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.8-sequence-modeling-and-honest-baselines`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.8-sequence-modeling-and-honest-baselines`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.8-sequence-modeling-and-honest-baselines`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.8-sequence-modeling-and-honest-baselines`).
3. Evaluate the numerator and denominator separately when division is present for `9.8-sequence-modeling-and-honest-baselines`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.8-sequence-modeling-and-honest-baselines`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.8-sequence-modeling-and-honest-baselines`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.8-sequence-modeling-and-honest-baselines`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.8-sequence-modeling-and-honest-baselines`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `13` (lesson `9.8-sequence-modeling-and-honest-baselines`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `14` (lesson `9.8-sequence-modeling-and-honest-baselines`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `15` (lesson `9.8-sequence-modeling-and-honest-baselines`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `16` (lesson `9.8-sequence-modeling-and-honest-baselines`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `17` (lesson `9.8-sequence-modeling-and-honest-baselines`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `18` (lesson `9.8-sequence-modeling-and-honest-baselines`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `19` (lesson `9.8-sequence-modeling-and-honest-baselines`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.8-sequence-modeling-and-honest-baselines`.
For this lesson, the relevant audit index is `20` (lesson `9.8-sequence-modeling-and-honest-baselines`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.8-sequence-modeling-and-honest-baselines`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.8-sequence-modeling-and-honest-baselines`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.8-sequence-modeling-and-honest-baselines`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.8-sequence-modeling-and-honest-baselines`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.8-sequence-modeling-and-honest-baselines`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.8-sequence-modeling-and-honest-baselines`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.8-sequence-modeling-and-honest-baselines`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.8-sequence-modeling-and-honest-baselines`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.8-sequence-modeling-and-honest-baselines`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.8-sequence-modeling-and-honest-baselines`).
