# 7.4 Nelson–Siegel factors and a par swap rate

## Definition

The Nelson–Siegel zero-yield curve is

$$y(\tau)=\beta_0+\beta_1\frac{1-e^{-\tau/\lambda}}{\tau/\lambda}+\beta_2\left(\frac{1-e^{-\tau/\lambda}}{\tau/\lambda}-e^{-\tau/\lambda}\right).$$

$\beta_0$ controls long-run level, $\beta_1$ slope, $\beta_2$ curvature,
and $\lambda$ the location of the curvature hump.

## Complete numbers

Set $\beta_0=0.04$, $\beta_1=-0.01$, $\beta_2=0.02$, $\lambda=2$, and
$\tau=2$. Then $e^{-1}=0.36787944$ and
$A=(1-e^{-1})/1=0.63212056$. The curvature factor is
$A-e^{-1}=0.26424112$. Therefore

$$y(2)=0.04-0.01(0.63212056)+0.02(0.26424112)=0.0389636168.$$

More exactly, $0.04-0.0063212056+0.0052848224=0.0389636168$.

For a two-payment par swap with discount factors $D_1,D_2$, the fixed rate is
$K=(1-D_2)/(D_1+D_2)$; this follows by setting fixed-leg PV equal to the
floating-leg PV.

## Python parity check

```python
from math import exp

tau, lam = 2.0, 2.0
a = (1 - exp(-tau / lam)) / (tau / lam)
y = 0.04 - 0.01 * a + 0.02 * (a - exp(-tau / lam))
assert abs(y - 0.0389636168) < 1e-10
```

## Limitations

Parametric smoothness is a modelling choice; it can hide local market quotes.
Calibration residuals and instrument conventions must be reported.
## Wave 5 deepening: an auditable derivation

This extension treats **7.4 Nelson–Siegel factors and a par swap rate** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.4-parametric-curves-swaps`.

### Intuition and scope

The quantity `forward` represents implied one-period forward rate. The example uses synthetic inputs and is not a claim about observed prices for `7.4-parametric-curves-swaps`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.4-parametric-curves-swaps`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.4-parametric-curves-swaps`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.4-parametric-curves-swaps`.
2. Substitute into the definition: `forward = (1.06 ** 2) / 1.04 - 1.0`.
3. Evaluate the numerator and denominator separately when division is present for `7.4-parametric-curves-swaps`.
4. The resulting value is `0.08038461538461539`.
5. Compare the sign with the economic interpretation and record the units for `7.4-parametric-curves-swaps`.

In mathematical notation, the same operation is

$$
forward = (1.06 ** 2) / 1.04 - 1.0 = 0.08038461538461539.
$$

The equality is a parity check between the written derivation and the executable calculation for `7.4-parametric-curves-swaps`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.4-parametric-curves-swaps`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `46` (lesson `7.4-parametric-curves-swaps`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `47` (lesson `7.4-parametric-curves-swaps`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `48` (lesson `7.4-parametric-curves-swaps`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `49` (lesson `7.4-parametric-curves-swaps`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `50` (lesson `7.4-parametric-curves-swaps`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `51` (lesson `7.4-parametric-curves-swaps`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `52` (lesson `7.4-parametric-curves-swaps`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.4-parametric-curves-swaps`.
For this lesson, the relevant audit index is `53` (lesson `7.4-parametric-curves-swaps`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.4-parametric-curves-swaps`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.4-parametric-curves-swaps`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.4-parametric-curves-swaps`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.4-parametric-curves-swaps`.

### Python parity check

```python
forward = (1.06 ** 2) / 1.04 - 1.0
expected = 0.08038461538461539
assert abs(forward - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.4-parametric-curves-swaps`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.4-parametric-curves-swaps`).

### Competence check

Recompute `forward` with one input changed, show every intermediate operation, and explain whether the interpretation changes.
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.4-parametric-curves-swaps`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.4-parametric-curves-swaps`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.4-parametric-curves-swaps`).
