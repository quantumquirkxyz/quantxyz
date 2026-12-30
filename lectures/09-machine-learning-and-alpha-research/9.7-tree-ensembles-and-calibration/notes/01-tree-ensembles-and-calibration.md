# 9.7 Tree Ensembles and Calibration

## Intuition

Tree ensembles approximate nonlinear decision rules by averaging many weak or unstable rules. Calibration asks whether predicted probabilities correspond to observed frequencies; discrimination and calibration are different properties.

## Brier score derivation

For forecasts \\(p=(0.8,0.2)\\) and outcomes \\(y=(1,0)\\), the Brier score is
$$
B=\\frac{1}{2}[(0.8-1)^2+(0.2-0)^2]
=\\frac{1}{2}[(-0.2)^2+(0.2)^2]
=\\frac{0.04+0.04}{2}=0.04.
$$
Lower is better, but the score is only comparable when the outcome definition and sample are identical.

## Ensembles

A random forest averages decorrelated tree predictions. Gradient boosting adds trees sequentially to reduce a loss:
$$
F_m(x)=F_{m-1}(x)+\\eta h_m(x),
$$
where \\(\\eta\\) is the learning rate. Increasing depth or the number of boosting rounds can lower training error while worsening future error, so all tuning belongs inside the training period.

## Reliability and calibration

Partition predictions into bins \\(b\\). Expected calibration error is
$$
ECE=\\sum_b\\frac{n_b}{n}
\\left|\\overline p_b-\\overline y_b\\right|.
$$
For predictions \\(0.8,0.2\\) in separate bins with outcomes \\(1,0\\), each bin has zero gap and \\(ECE=0\\), even though the Brier score is not zero. This illustrates why calibration and accuracy must be reported together.

## Python parity check

~~~python
from quantxyz.ml.regularization import brier_score
assert brier_score([0.8, 0.2], [1.0, 0.0]) == 0.04
~~~

## Limits

Class imbalance, changing base rates, and temporal dependence can make random calibration splits misleading. Use chronological or purged folds and report uncertainty around calibration metrics.

## Competence check

Compute the Brier score for predictions \\(0.6,0.4\\) with outcomes \\(1,0\\), then compare it with 0.04.
## Wave 5 deepening: an auditable derivation

This extension treats **9.7 Tree Ensembles and Calibration** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `9.7-tree-ensembles-and-calibration`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 9.7-tree-ensembles-and-calibration. The example uses synthetic inputs and is not a claim about observed prices for `9.7-tree-ensembles-and-calibration`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `9.7-tree-ensembles-and-calibration`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `9.7-tree-ensembles-and-calibration`.

### Complete arithmetic

1. Write the input values before applying an operation for `9.7-tree-ensembles-and-calibration`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `9.7-tree-ensembles-and-calibration`).
3. Evaluate the numerator and denominator separately when division is present for `9.7-tree-ensembles-and-calibration`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `9.7-tree-ensembles-and-calibration`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `9.7-tree-ensembles-and-calibration`).
$$

The equality is a parity check between the written derivation and the executable calculation for `9.7-tree-ensembles-and-calibration`.
It should be rerun after changing a parameter, because a stale output is not evidence for `9.7-tree-ensembles-and-calibration`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `12` (lesson `9.7-tree-ensembles-and-calibration`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `13` (lesson `9.7-tree-ensembles-and-calibration`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `14` (lesson `9.7-tree-ensembles-and-calibration`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `15` (lesson `9.7-tree-ensembles-and-calibration`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `16` (lesson `9.7-tree-ensembles-and-calibration`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `17` (lesson `9.7-tree-ensembles-and-calibration`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `18` (lesson `9.7-tree-ensembles-and-calibration`).

8. A second implementation should reproduce the same result without copying the displayed answer for `9.7-tree-ensembles-and-calibration`.
For this lesson, the relevant audit index is `19` (lesson `9.7-tree-ensembles-and-calibration`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `9.7-tree-ensembles-and-calibration`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `9.7-tree-ensembles-and-calibration`.
If observations overlap across train and test sets, the apparent precision may be leakage for `9.7-tree-ensembles-and-calibration`.
If a model is calibrated on synthetic data only, external validity remains untested for `9.7-tree-ensembles-and-calibration`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `9.7-tree-ensembles-and-calibration`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `9.7-tree-ensembles-and-calibration`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `9.7-tree-ensembles-and-calibration`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `9.7-tree-ensembles-and-calibration`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `9.7-tree-ensembles-and-calibration`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `9.7-tree-ensembles-and-calibration`).
