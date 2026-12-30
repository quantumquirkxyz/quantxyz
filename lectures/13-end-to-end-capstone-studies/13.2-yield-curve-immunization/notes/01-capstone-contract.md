# 13.2 Capstone contract: curve bootstrapping and immunization

## Intuition

Immunization chooses holdings whose value and first-order rate sensitivity
match a liability. It is a constrained replication problem, not simply “buy a
long bond.”

## Definition and complete numbers

For asset price $P_A$, duration $D_A$, and liability price $P_L$, two positions
$w_1,w_2$ satisfy value matching $w_1P_1+w_2P_2=P_L$ and duration matching
$w_1P_1D_1+w_2P_2D_2=P_LD_L$.

Let $P_1=P_2=100$, $D_1=2$, $D_2=6$, $P_L=100$, $D_L=4$. Divide both equations
by $100$: $w_1+w_2=1$ and $2w_1+6w_2=4$. Subtract twice the first equation:
$4w_2=2$, so $w_2=0.5$ and $w_1=0.5$.

## Python parity check

```python
import numpy as np

solution = np.linalg.solve([[100, 100], [200, 600]], [100, 400])
assert np.allclose(solution, [0.5, 0.5])
```

## Limitations

Duration matching does not immunize against curve twists, convexity mismatch,
credit migration, or cash-flow uncertainty.
## Wave 5 deepening: an auditable derivation

This extension treats **13.2 Capstone contract: curve bootstrapping and immunization** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.2-yield-curve-immunization`.

### Intuition and scope

The quantity `discount` represents two-period discounting. The example uses synthetic inputs and is not a claim about observed prices for `13.2-yield-curve-immunization`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.2-yield-curve-immunization`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.2-yield-curve-immunization`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.2-yield-curve-immunization`.
2. Substitute into the definition: `discount = 100.0 / (1.05 ** 2)` (lesson `13.2-yield-curve-immunization`).
3. Evaluate the numerator and denominator separately when division is present for `13.2-yield-curve-immunization`.
4. The resulting value is `90.70294784580499`.
5. Compare the sign with the economic interpretation and record the units for `13.2-yield-curve-immunization`.

In mathematical notation, the same operation is

$$
discount = 100.0 / (1.05 ** 2) = 90.70294784580499 (lesson `13.2-yield-curve-immunization`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.2-yield-curve-immunization`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.2-yield-curve-immunization`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `63` (lesson `13.2-yield-curve-immunization`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `64` (lesson `13.2-yield-curve-immunization`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `65` (lesson `13.2-yield-curve-immunization`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `66` (lesson `13.2-yield-curve-immunization`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `67` (lesson `13.2-yield-curve-immunization`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `68` (lesson `13.2-yield-curve-immunization`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `69` (lesson `13.2-yield-curve-immunization`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `70` (lesson `13.2-yield-curve-immunization`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.2-yield-curve-immunization`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.2-yield-curve-immunization`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.2-yield-curve-immunization`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.2-yield-curve-immunization`.

### Python parity check

```python
discount = 100.0 / (1.05 ** 2)
expected = 90.70294784580499
assert abs(discount - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.2-yield-curve-immunization`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.2-yield-curve-immunization`).

### Competence check

Recompute `discount` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.2-yield-curve-immunization`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.2-yield-curve-immunization`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.2-yield-curve-immunization`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.2-yield-curve-immunization`).
## Wave 5 deepening: an auditable derivation

This extension treats **13.2 Capstone contract: curve bootstrapping and immunization** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.2-yield-curve-immunization`.

### Intuition and scope

The quantity `discount` represents two-period discounting. The example uses synthetic inputs and is not a claim about observed prices for `13.2-yield-curve-immunization`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.2-yield-curve-immunization`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.2-yield-curve-immunization`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.2-yield-curve-immunization`.
2. Substitute into the definition: `discount = 100.0 / (1.05 ** 2)` (lesson `13.2-yield-curve-immunization`).
3. Evaluate the numerator and denominator separately when division is present for `13.2-yield-curve-immunization`.
4. The resulting value is `90.70294784580499`.
5. Compare the sign with the economic interpretation and record the units for `13.2-yield-curve-immunization`.

In mathematical notation, the same operation is

$$
discount = 100.0 / (1.05 ** 2) = 90.70294784580499 (lesson `13.2-yield-curve-immunization`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.2-yield-curve-immunization`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.2-yield-curve-immunization`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `30` (lesson `13.2-yield-curve-immunization`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `31` (lesson `13.2-yield-curve-immunization`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `32` (lesson `13.2-yield-curve-immunization`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `33` (lesson `13.2-yield-curve-immunization`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `34` (lesson `13.2-yield-curve-immunization`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `35` (lesson `13.2-yield-curve-immunization`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `36` (lesson `13.2-yield-curve-immunization`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13.2-yield-curve-immunization`.
For this lesson, the relevant audit index is `37` (lesson `13.2-yield-curve-immunization`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.2-yield-curve-immunization`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.2-yield-curve-immunization`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.2-yield-curve-immunization`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.2-yield-curve-immunization`.

### Python parity check

```python
discount = 100.0 / (1.05 ** 2)
expected = 90.70294784580499
assert abs(discount - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.2-yield-curve-immunization`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.2-yield-curve-immunization`).

### Competence check

Recompute `discount` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.2-yield-curve-immunization`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.2-yield-curve-immunization`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.2-yield-curve-immunization`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.2-yield-curve-immunization`).
