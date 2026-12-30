# 13.4 Capstone contract: synthetic limit-order-book execution

## Intuition and definition

Execution research compares a schedule against a benchmark while accounting for
spread, fees, and impact. Implementation shortfall is

$$IS=\text{actual cost}-\text{decision price cost}.$$

For a buy order of $q$ units, decision price $p_0$, and fills $(q_i,p_i)$,
$IS=\sum_iq_ip_i-qp_0+\text{fees}$.

## Complete numbers

Buy $q=10$ at decision price $100$. Fill five at $100.10$ and five at
$100.30$; actual cost is $5(100.10)+5(100.30)=1002$. Decision cost is
$10(100)=1000$. With a fee of $0.50$, $IS=1002-1000+0.50=2.50$.

## Python parity check

```python
actual = 5 * 100.10 + 5 * 100.30
shortfall = actual - 10 * 100.0 + 0.50
assert abs(shortfall - 2.50) < 1e-12
```

## Limitations

Synthetic books do not reproduce queue position, cancellations, latency, or
adversarial order flow. The benchmark must expose these assumptions.
## Wave 5 deepening: an auditable derivation

This extension treats **13.4 Capstone contract: synthetic limit-order-book execution** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.4-lob-impact-execution-benchmark`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 13.4-lob-impact-execution-benchmark. The example uses synthetic inputs and is not a claim about observed prices for `13.4-lob-impact-execution-benchmark`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.4-lob-impact-execution-benchmark`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.4-lob-impact-execution-benchmark`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.4-lob-impact-execution-benchmark`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `13.4-lob-impact-execution-benchmark`).
3. Evaluate the numerator and denominator separately when division is present for `13.4-lob-impact-execution-benchmark`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `13.4-lob-impact-execution-benchmark`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `13.4-lob-impact-execution-benchmark`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.4-lob-impact-execution-benchmark`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.4-lob-impact-execution-benchmark`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `65` (lesson `13.4-lob-impact-execution-benchmark`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `66` (lesson `13.4-lob-impact-execution-benchmark`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `67` (lesson `13.4-lob-impact-execution-benchmark`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `68` (lesson `13.4-lob-impact-execution-benchmark`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `69` (lesson `13.4-lob-impact-execution-benchmark`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `70` (lesson `13.4-lob-impact-execution-benchmark`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `71`.

8. A second implementation should reproduce the same result without copying the displayed answer for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `72`.

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.4-lob-impact-execution-benchmark`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.4-lob-impact-execution-benchmark`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.4-lob-impact-execution-benchmark`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.4-lob-impact-execution-benchmark`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.4-lob-impact-execution-benchmark`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.4-lob-impact-execution-benchmark`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.4-lob-impact-execution-benchmark`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.4-lob-impact-execution-benchmark`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.4-lob-impact-execution-benchmark`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.4-lob-impact-execution-benchmark`).
## Wave 5 deepening: an auditable derivation

This extension treats **13.4 Capstone contract: synthetic limit-order-book execution** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13.4-lob-impact-execution-benchmark`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 13.4-lob-impact-execution-benchmark. The example uses synthetic inputs and is not a claim about observed prices for `13.4-lob-impact-execution-benchmark`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13.4-lob-impact-execution-benchmark`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13.4-lob-impact-execution-benchmark`.

### Complete arithmetic

1. Write the input values before applying an operation for `13.4-lob-impact-execution-benchmark`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `13.4-lob-impact-execution-benchmark`).
3. Evaluate the numerator and denominator separately when division is present for `13.4-lob-impact-execution-benchmark`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `13.4-lob-impact-execution-benchmark`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `13.4-lob-impact-execution-benchmark`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13.4-lob-impact-execution-benchmark`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13.4-lob-impact-execution-benchmark`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `32` (lesson `13.4-lob-impact-execution-benchmark`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `33` (lesson `13.4-lob-impact-execution-benchmark`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `34` (lesson `13.4-lob-impact-execution-benchmark`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `35` (lesson `13.4-lob-impact-execution-benchmark`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `36` (lesson `13.4-lob-impact-execution-benchmark`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `37` (lesson `13.4-lob-impact-execution-benchmark`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `38` (lesson `13.4-lob-impact-execution-benchmark`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13.4-lob-impact-execution-benchmark`.
For this lesson, the relevant audit index is `39` (lesson `13.4-lob-impact-execution-benchmark`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13.4-lob-impact-execution-benchmark`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13.4-lob-impact-execution-benchmark`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13.4-lob-impact-execution-benchmark`.
If a model is calibrated on synthetic data only, external validity remains untested for `13.4-lob-impact-execution-benchmark`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13.4-lob-impact-execution-benchmark`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13.4-lob-impact-execution-benchmark`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13.4-lob-impact-execution-benchmark`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13.4-lob-impact-execution-benchmark`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13.4-lob-impact-execution-benchmark`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13.4-lob-impact-execution-benchmark`).
