# 7.6 Hazard rates, survival, and a structural default threshold

## Intuition and definition

With a constant hazard rate $h$, survival to time $t$ is

$$S(t)=\Pr(\tau>t)=e^{-ht}.$$

The default probability over $[0,t]$ is $1-S(t)$. A reduced-form model does
not explain why the issuer defaults; it models the arrival intensity.

## Complete numbers

For $h=0.02$ and $t=3$, $ht=0.06$ and $e^{-0.06}=0.94176453$. Thus
$S(3)=94.176453\%$ and the cumulative default probability is
$1-0.94176453=0.05823547$, or $5.823547\%$.

If recovery is $40\%$, a rough expected loss per unit notional is
$0.05823547(1-0.40)=0.03494128$ before discounting and timing effects.

## Python parity check

```python
from math import exp

survival = exp(-0.02 * 3.0)
assert abs(survival - 0.9417645336) < 1e-9
assert abs((1 - survival) * 0.60 - 0.0349412798) < 1e-9
```

## Limitations

Hazard rates, recovery, and discounting are uncertain and may be correlated.
The arithmetic is educational, not a credit opinion.
## Wave 5 deepening: an auditable derivation

This extension treats **7.6 Hazard rates, survival, and a structural default threshold** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.6-credit-risk`.

### Intuition and scope

The quantity `loss` represents parametric one-tail loss estimate. The example uses synthetic inputs and is not a claim about observed prices for `7.6-credit-risk`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.6-credit-risk`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.6-credit-risk`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.6-credit-risk`.
2. Substitute into the definition: `loss = 100.0 * 0.02 * 1.65` (lesson `7.6-credit-risk`).
3. Evaluate the numerator and denominator separately when division is present for `7.6-credit-risk`.
4. The resulting value is `3.3`.
5. Compare the sign with the economic interpretation and record the units for `7.6-credit-risk`.

In mathematical notation, the same operation is

$$
loss = 100.0 * 0.02 * 1.65 = 3.3 (lesson `7.6-credit-risk`).
$$

The equality is a parity check between the written derivation and the executable calculation for `7.6-credit-risk`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.6-credit-risk`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.6-credit-risk`.
For this lesson, the relevant audit index is `48` (lesson `7.6-credit-risk`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.6-credit-risk`.
For this lesson, the relevant audit index is `49` (lesson `7.6-credit-risk`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.6-credit-risk`.
For this lesson, the relevant audit index is `50` (lesson `7.6-credit-risk`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.6-credit-risk`.
For this lesson, the relevant audit index is `51` (lesson `7.6-credit-risk`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.6-credit-risk`.
For this lesson, the relevant audit index is `52` (lesson `7.6-credit-risk`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.6-credit-risk`.
For this lesson, the relevant audit index is `53` (lesson `7.6-credit-risk`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.6-credit-risk`.
For this lesson, the relevant audit index is `54` (lesson `7.6-credit-risk`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.6-credit-risk`.
For this lesson, the relevant audit index is `55` (lesson `7.6-credit-risk`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.6-credit-risk`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.6-credit-risk`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.6-credit-risk`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.6-credit-risk`.

### Python parity check

```python
loss = 100.0 * 0.02 * 1.65
expected = 3.3
assert abs(loss - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.6-credit-risk`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.6-credit-risk`).

### Competence check

Recompute `loss` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `7.6-credit-risk`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.6-credit-risk`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.6-credit-risk`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.6-credit-risk`).
## Wave 5 deepening: an auditable derivation

This extension treats **7.6 Hazard rates, survival, and a structural default threshold** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.6-credit-risk`.

### Intuition and scope

The quantity `loss` represents parametric one-tail loss estimate. The example uses synthetic inputs and is not a claim about observed prices for `7.6-credit-risk`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.6-credit-risk`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.6-credit-risk`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.6-credit-risk`.
2. Substitute into the definition: `loss = 100.0 * 0.02 * 1.65` (lesson `7.6-credit-risk`).
3. Evaluate the numerator and denominator separately when division is present for `7.6-credit-risk`.
4. The resulting value is `3.3`.
5. Compare the sign with the economic interpretation and record the units for `7.6-credit-risk`.

In mathematical notation, the same operation is

$$
loss = 100.0 * 0.02 * 1.65 = 3.3 (lesson `7.6-credit-risk`).
$$

The equality is a parity check between the written derivation and the executable calculation for `7.6-credit-risk`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.6-credit-risk`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.6-credit-risk`.
For this lesson, the relevant audit index is `13` (lesson `7.6-credit-risk`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.6-credit-risk`.
For this lesson, the relevant audit index is `14` (lesson `7.6-credit-risk`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.6-credit-risk`.
For this lesson, the relevant audit index is `15` (lesson `7.6-credit-risk`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.6-credit-risk`.
For this lesson, the relevant audit index is `16` (lesson `7.6-credit-risk`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.6-credit-risk`.
For this lesson, the relevant audit index is `17` (lesson `7.6-credit-risk`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.6-credit-risk`.
For this lesson, the relevant audit index is `18` (lesson `7.6-credit-risk`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.6-credit-risk`.
For this lesson, the relevant audit index is `19` (lesson `7.6-credit-risk`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.6-credit-risk`.
For this lesson, the relevant audit index is `20` (lesson `7.6-credit-risk`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.6-credit-risk`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.6-credit-risk`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.6-credit-risk`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.6-credit-risk`.

### Python parity check

```python
loss = 100.0 * 0.02 * 1.65
expected = 3.3
assert abs(loss - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.6-credit-risk`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.6-credit-risk`).

### Competence check

Recompute `loss` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `7.6-credit-risk`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.6-credit-risk`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.6-credit-risk`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.6-credit-risk`).
