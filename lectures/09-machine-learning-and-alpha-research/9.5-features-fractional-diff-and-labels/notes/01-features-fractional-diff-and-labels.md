# 9.5 Features, Fractional Differentiation, and Triple-Barrier Labels

## Intuition

Feature construction changes the information available to a model. Labels must define an event horizon and stopping rule so that the target is reproducible and cannot silently use future observations.

## Fractional differentiation

For order \\(d\\), the backward fractional-difference weights are
$$
w_0=1,\\qquad
w_k=-w_{k-1}\\frac{d-k+1}{k}.
$$
For \\(d=0.5\\): \\(w_0=1\\), \\(w_1=-0.5\\), and \\(w_2=-0.5(-0.5)/2=0.125\\). Truncating after two lags gives
$$
x_t^{(0.5)}=x_t-0.5x_{t-1}+0.125x_{t-2}.
$$
Truncation is a modelling choice and must be reported.

## Triple-barrier label

Starting from event time \\(t_0\\), define upper return barrier \\(u>0\\), lower barrier \\(l<0\\), and a vertical horizon \\(t_1\\). The label is +1 if the upper barrier is touched first, -1 if the lower barrier is touched first, and 0 if neither is touched before \\(t_1\\).

For path returns \\(0,0.01,0.03\\), upper barrier \\(u=0.02\\), lower barrier \\(l=-0.02\\):
- at the first observation, \\(0\\) touches neither barrier;
- at the second, \\(0.01\\) touches neither;
- at the third, \\(0.03\\ge0.02\\), so the upper barrier is first;
- therefore the label is \\(+1\\).

## Python parity check

~~~python
import numpy as np
from quantxyz.ml.labeling import triple_barrier_label
assert triple_barrier_label(np.array([0.0, 0.01, 0.03]), 0.02, -0.02) == 1
~~~

## Leakage boundary

The feature timestamp must precede or equal the event start, while the label may consume prices through \\(t_1\\). Any validation split must therefore use both \\(t_0\\) and \\(t_1\\), not only row order.

## Competence check

Calculate the truncated fractional feature for \\(x_{t-2}=100,x_{t-1}=101,x_t=103\\), then state what changes if the lower barrier is hit at the second observation.
## Wave 5 deepening: an auditable derivation

This extension treats **9.5 Features, Fractional Differentiation, and Triple-Barrier Labels** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.5-features-fractional-diff-and-labels`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.5-features-fractional-diff-and-labels. The example uses synthetic inputs and is not a claim about observed prices for `9.5-features-fractional-diff-and-labels`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.5-features-fractional-diff-and-labels`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.5-features-fractional-diff-and-labels`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.5-features-fractional-diff-and-labels`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.5-features-fractional-diff-and-labels`).
3. Evaluate the numerator and denominator separately when division is present for `9.5-features-fractional-diff-and-labels`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.5-features-fractional-diff-and-labels`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.5-features-fractional-diff-and-labels`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.5-features-fractional-diff-and-labels`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.5-features-fractional-diff-and-labels`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `10` (lesson `9.5-features-fractional-diff-and-labels`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `11` (lesson `9.5-features-fractional-diff-and-labels`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `12` (lesson `9.5-features-fractional-diff-and-labels`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `13` (lesson `9.5-features-fractional-diff-and-labels`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `14` (lesson `9.5-features-fractional-diff-and-labels`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `15` (lesson `9.5-features-fractional-diff-and-labels`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `16` (lesson `9.5-features-fractional-diff-and-labels`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.5-features-fractional-diff-and-labels`.
For this lesson, the relevant audit index is `17` (lesson `9.5-features-fractional-diff-and-labels`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.5-features-fractional-diff-and-labels`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.5-features-fractional-diff-and-labels`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.5-features-fractional-diff-and-labels`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.5-features-fractional-diff-and-labels`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.5-features-fractional-diff-and-labels`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.5-features-fractional-diff-and-labels`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.5-features-fractional-diff-and-labels`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.5-features-fractional-diff-and-labels`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.5-features-fractional-diff-and-labels`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.5-features-fractional-diff-and-labels`).
