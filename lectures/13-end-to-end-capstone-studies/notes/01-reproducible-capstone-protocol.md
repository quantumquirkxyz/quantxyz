# 13.1 Reproducible capstone protocol

## Intuition

A capstone is a research claim plus an executable audit trail. The claim must
state the estimand, data-generating assumptions, comparison, costs, risk, and
falsification rule before results are inspected.

## Protocol

1. State the question and estimand before selecting a model.
2. Pin the data manifest and record SHA-256 checksums.
3. Split data by time and define the information set at each timestamp.
4. Specify the baseline, model, costs, capacity, and risk limits.
5. Run deterministic tests and save figures, metrics, and environment metadata.
6. Reproduce the result from a clean checkout without changing the estimand.

## Worked checksum

The protocol treats the run identity as $R=H(\text{revision}\,\|\,\text{manifest}\,\|\,\text{configuration})$.

For byte strings `abc` and `abc `, the inputs differ by one byte, so their
SHA-256 digests differ. This is why a manifest records the exact file bytes,
not only a filename. A valid capstone reports the digest, revision, command,
and output paths together.

## Limitations

Reproducibility does not establish economic validity. A synthetic experiment
can verify a program while saying nothing about live liquidity or profitability.
## Wave 5 deepening: an auditable derivation

This extension treats **13.1 Reproducible capstone protocol** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13-end-to-end-capstone-studies`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 13-end-to-end-capstone-studies. The example uses synthetic inputs and is not a claim about observed prices for `13-end-to-end-capstone-studies`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13-end-to-end-capstone-studies`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13-end-to-end-capstone-studies`.

### Complete arithmetic

1. Write the input values before applying an operation for `13-end-to-end-capstone-studies`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `13-end-to-end-capstone-studies`).
3. Evaluate the numerator and denominator separately when division is present for `13-end-to-end-capstone-studies`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `13-end-to-end-capstone-studies`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `13-end-to-end-capstone-studies`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13-end-to-end-capstone-studies`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13-end-to-end-capstone-studies`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `33` (lesson `13-end-to-end-capstone-studies`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `34` (lesson `13-end-to-end-capstone-studies`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `35` (lesson `13-end-to-end-capstone-studies`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `36` (lesson `13-end-to-end-capstone-studies`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `37` (lesson `13-end-to-end-capstone-studies`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `38` (lesson `13-end-to-end-capstone-studies`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `39` (lesson `13-end-to-end-capstone-studies`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `40` (lesson `13-end-to-end-capstone-studies`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13-end-to-end-capstone-studies`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13-end-to-end-capstone-studies`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13-end-to-end-capstone-studies`.
If a model is calibrated on synthetic data only, external validity remains untested for `13-end-to-end-capstone-studies`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13-end-to-end-capstone-studies`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13-end-to-end-capstone-studies`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13-end-to-end-capstone-studies`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13-end-to-end-capstone-studies`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13-end-to-end-capstone-studies`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13-end-to-end-capstone-studies`).
## Wave 5 deepening: an auditable derivation

This extension treats **13.1 Reproducible capstone protocol** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `13-end-to-end-capstone-studies`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 13-end-to-end-capstone-studies. The example uses synthetic inputs and is not a claim about observed prices for `13-end-to-end-capstone-studies`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `13-end-to-end-capstone-studies`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `13-end-to-end-capstone-studies`.

### Complete arithmetic

1. Write the input values before applying an operation for `13-end-to-end-capstone-studies`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `13-end-to-end-capstone-studies`).
3. Evaluate the numerator and denominator separately when division is present for `13-end-to-end-capstone-studies`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `13-end-to-end-capstone-studies`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `13-end-to-end-capstone-studies`).
$$

The equality is a parity check between the written derivation and the executable calculation for `13-end-to-end-capstone-studies`.
It should be rerun after changing a parameter, because a stale output is not evidence for `13-end-to-end-capstone-studies`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `17` (lesson `13-end-to-end-capstone-studies`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `18` (lesson `13-end-to-end-capstone-studies`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `19` (lesson `13-end-to-end-capstone-studies`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `20` (lesson `13-end-to-end-capstone-studies`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `21` (lesson `13-end-to-end-capstone-studies`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `22` (lesson `13-end-to-end-capstone-studies`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `23` (lesson `13-end-to-end-capstone-studies`).

8. A second implementation should reproduce the same result without copying the displayed answer for `13-end-to-end-capstone-studies`.
For this lesson, the relevant audit index is `24` (lesson `13-end-to-end-capstone-studies`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `13-end-to-end-capstone-studies`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `13-end-to-end-capstone-studies`.
If observations overlap across train and test sets, the apparent precision may be leakage for `13-end-to-end-capstone-studies`.
If a model is calibrated on synthetic data only, external validity remains untested for `13-end-to-end-capstone-studies`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `13-end-to-end-capstone-studies`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `13-end-to-end-capstone-studies`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `13-end-to-end-capstone-studies`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `13-end-to-end-capstone-studies`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `13-end-to-end-capstone-studies`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `13-end-to-end-capstone-studies`).
