# 13.1 Capstone contract: options surface and discrete hedging

## Intuition

The capstone is a chain: specify quotes, calibrate a surface, test arbitrage,
hedge at discrete times, and report hedging error after costs. A chart without
the contract, split, and replay seed is not a research result.

## Definition and numerical target

For a delta-hedged option with portfolio values $V_t$, the hedging error is
$E_T=V_T-\text{payoff}_T$. If simulated terminal errors are $(-1,2,3)$,
the sample mean is $(-1+2+3)/3=4/3=1.333333$ and the mean absolute error is
$(1+2+3)/3=2$.

## Python parity check

```python
import numpy as np

errors = np.array([-1.0, 2.0, 3.0])
assert np.isclose(errors.mean(), 4.0 / 3.0)
assert np.isclose(np.abs(errors).mean(), 2.0)
```

## Limitations

Synthetic option quotes cannot establish live calibration quality. The study
must include bid/ask costs, no-arbitrage diagnostics, and an out-of-sample path.
## Wave 5 deepening: an auditable derivation

This extension treats **13.1 Capstone contract: options surface and discrete hedging** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.1-options-surface-delta-hedging`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 13.1-options-surface-delta-hedging. The example uses synthetic inputs and is not a claim about observed prices for `13.1-options-surface-delta-hedging`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.1-options-surface-delta-hedging`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.1-options-surface-delta-hedging`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.1-options-surface-delta-hedging`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `13.1-options-surface-delta-hedging`).
3. Evaluate the numerator and denominator separately when division is present for `13.1-options-surface-delta-hedging`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `13.1-options-surface-delta-hedging`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `13.1-options-surface-delta-hedging`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.1-options-surface-delta-hedging`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.1-options-surface-delta-hedging`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `62` (lesson `13.1-options-surface-delta-hedging`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `63` (lesson `13.1-options-surface-delta-hedging`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `64` (lesson `13.1-options-surface-delta-hedging`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `65` (lesson `13.1-options-surface-delta-hedging`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `66` (lesson `13.1-options-surface-delta-hedging`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `67` (lesson `13.1-options-surface-delta-hedging`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `68` (lesson `13.1-options-surface-delta-hedging`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `69` (lesson `13.1-options-surface-delta-hedging`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.1-options-surface-delta-hedging`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.1-options-surface-delta-hedging`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.1-options-surface-delta-hedging`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.1-options-surface-delta-hedging`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.1-options-surface-delta-hedging`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.1-options-surface-delta-hedging`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.1-options-surface-delta-hedging`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.1-options-surface-delta-hedging`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.1-options-surface-delta-hedging`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.1-options-surface-delta-hedging`).
## Wave 5 deepening: an auditable derivation

This extension treats **13.1 Capstone contract: options surface and discrete hedging** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.1-options-surface-delta-hedging`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 13.1-options-surface-delta-hedging. The example uses synthetic inputs and is not a claim about observed prices for `13.1-options-surface-delta-hedging`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.1-options-surface-delta-hedging`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.1-options-surface-delta-hedging`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.1-options-surface-delta-hedging`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `13.1-options-surface-delta-hedging`).
3. Evaluate the numerator and denominator separately when division is present for `13.1-options-surface-delta-hedging`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `13.1-options-surface-delta-hedging`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `13.1-options-surface-delta-hedging`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.1-options-surface-delta-hedging`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.1-options-surface-delta-hedging`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `29` (lesson `13.1-options-surface-delta-hedging`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `30` (lesson `13.1-options-surface-delta-hedging`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `31` (lesson `13.1-options-surface-delta-hedging`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `32` (lesson `13.1-options-surface-delta-hedging`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `33` (lesson `13.1-options-surface-delta-hedging`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `34` (lesson `13.1-options-surface-delta-hedging`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `35` (lesson `13.1-options-surface-delta-hedging`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13.1-options-surface-delta-hedging`.
For this lesson, the relevant audit index is `36` (lesson `13.1-options-surface-delta-hedging`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.1-options-surface-delta-hedging`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.1-options-surface-delta-hedging`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.1-options-surface-delta-hedging`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.1-options-surface-delta-hedging`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.1-options-surface-delta-hedging`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.1-options-surface-delta-hedging`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.1-options-surface-delta-hedging`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.1-options-surface-delta-hedging`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.1-options-surface-delta-hedging`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.1-options-surface-delta-hedging`).
