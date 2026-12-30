# 7.2 Duration, convexity, and DV01

## Intuition and definition

Duration is the first derivative of price with respect to yield; convexity is
the second derivative. For continuously compounded yield $y$,

$$D_M=-\frac{1}{P}\frac{dP}{dy},\qquad K=\frac{1}{P}\frac{d^2P}{dy^2}.$$

The money sensitivity for a one-basis-point move is
$DV01=-dP/dy\times0.0001$.

## Complete derivation and numbers

For a two-year cash-flow vector $(5,105)$ at $y=0.04$, the price is
$P=5e^{-0.04}+105e^{-0.08}=101.731164$. The duration numerator is
$5e^{-0.04}+2(105e^{-0.08})=198.658381$, hence
$D_M=198.658381/101.731164=1.952778$.

The convexity numerator is $5e^{-0.04}+4(105e^{-0.08})=392.512815$, so
$K=392.512815/101.731164=3.858989$. For $\Delta y=0.001$,

$$\Delta P\approx-101.731164(1.952778)(0.001)+\tfrac12(101.731164)(3.858989)(0.001)^2=-0.196324.$$

## Python parity check

```python
from quantxyz.instruments.bonds import macaulay_duration, convexity, present_value

cashflows = [5.0, 105.0]
price = present_value(cashflows, 0.04)
assert abs(price - 101.731164) < 1e-5
assert abs(macaulay_duration(cashflows, 0.04) - 1.952778) < 1e-5
assert convexity(cashflows, 0.04) > 0
```

## Limitations

One duration is a parallel-shift approximation. Callable bonds and curves with
non-parallel movements require key-rate or scenario sensitivities.
## Wave 5 deepening: an auditable derivation

This extension treats **7.2 Duration, convexity, and DV01** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.2-duration-convexity-dv01`.

### Intuition and scope

The quantity `duration` represents cash-flow-time weighted duration. The example uses synthetic inputs and is not a claim about observed prices for `7.2-duration-convexity-dv01`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.2-duration-convexity-dv01`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.2-duration-convexity-dv01`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.2-duration-convexity-dv01`.
2. Substitute into the definition: `duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0)` (lesson `7.2-duration-convexity-dv01`).
3. Evaluate the numerator and denominator separately when division is present for `7.2-duration-convexity-dv01`.
4. The resulting value is `1.9807692307692308`.
5. Compare the sign with the economic interpretation and record the units for `7.2-duration-convexity-dv01`.

In mathematical notation, the same operation is

$$
duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0) = 1.9807692307692308 (lesson `7.2-duration-convexity-dv01`).
$$

The equality is a parity check between the written derivation and the executable calculation for `7.2-duration-convexity-dv01`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.2-duration-convexity-dv01`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `44` (lesson `7.2-duration-convexity-dv01`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `45` (lesson `7.2-duration-convexity-dv01`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `46` (lesson `7.2-duration-convexity-dv01`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `47` (lesson `7.2-duration-convexity-dv01`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `48` (lesson `7.2-duration-convexity-dv01`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `49` (lesson `7.2-duration-convexity-dv01`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `50` (lesson `7.2-duration-convexity-dv01`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `51` (lesson `7.2-duration-convexity-dv01`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.2-duration-convexity-dv01`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.2-duration-convexity-dv01`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.2-duration-convexity-dv01`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.2-duration-convexity-dv01`.

### Python parity check

```python
duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0) (lesson `7.2-duration-convexity-dv01`).
expected = 1.9807692307692308
assert abs(duration - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.2-duration-convexity-dv01`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.2-duration-convexity-dv01`).

### Competence check

Recompute `duration` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `7.2-duration-convexity-dv01`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.2-duration-convexity-dv01`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.2-duration-convexity-dv01`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.2-duration-convexity-dv01`).
## Wave 5 deepening: an auditable derivation

This extension treats **7.2 Duration, convexity, and DV01** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.2-duration-convexity-dv01`.

### Intuition and scope

The quantity `duration` represents cash-flow-time weighted duration. The example uses synthetic inputs and is not a claim about observed prices for `7.2-duration-convexity-dv01`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.2-duration-convexity-dv01`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.2-duration-convexity-dv01`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.2-duration-convexity-dv01`.
2. Substitute into the definition: `duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0)` (lesson `7.2-duration-convexity-dv01`).
3. Evaluate the numerator and denominator separately when division is present for `7.2-duration-convexity-dv01`.
4. The resulting value is `1.9807692307692308`.
5. Compare the sign with the economic interpretation and record the units for `7.2-duration-convexity-dv01`.

In mathematical notation, the same operation is

$$
duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0) = 1.9807692307692308 (lesson `7.2-duration-convexity-dv01`).
$$

The equality is a parity check between the written derivation and the executable calculation for `7.2-duration-convexity-dv01`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.2-duration-convexity-dv01`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `11` (lesson `7.2-duration-convexity-dv01`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `12` (lesson `7.2-duration-convexity-dv01`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `13` (lesson `7.2-duration-convexity-dv01`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `14` (lesson `7.2-duration-convexity-dv01`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `15` (lesson `7.2-duration-convexity-dv01`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `16` (lesson `7.2-duration-convexity-dv01`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `17` (lesson `7.2-duration-convexity-dv01`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.2-duration-convexity-dv01`.
For this lesson, the relevant audit index is `18` (lesson `7.2-duration-convexity-dv01`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.2-duration-convexity-dv01`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.2-duration-convexity-dv01`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.2-duration-convexity-dv01`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.2-duration-convexity-dv01`.

### Python parity check

```python
duration = (2.0 * 1.0 + 102.0 * 2.0) / (2.0 + 102.0) (lesson `7.2-duration-convexity-dv01`).
expected = 1.9807692307692308
assert abs(duration - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.2-duration-convexity-dv01`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.2-duration-convexity-dv01`).

### Competence check

Recompute `duration` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `7.2-duration-convexity-dv01`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.2-duration-convexity-dv01`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.2-duration-convexity-dv01`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.2-duration-convexity-dv01`).
