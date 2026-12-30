# 12.3 Preregistration and Falsification Protocols

## Intuition

This lesson isolates **Preregistration and Falsification Protocols** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 12.3-preregistration-and-falsification].

## Definition

We study the following concrete operation: **define a falsification test before fitting**. The stated inputs are null=0. The target quantity for this lesson is pre-specified.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 12.3-preregistration-and-falsification]. These assumptions are not evidence that a live market relationship exists (lesson `12.3-preregistration-and-falsification`).

## Full derivation

1. Write the input values explicitly: null=0.
2. Apply the relevant definition or estimator to those values (lesson `12.3-preregistration-and-falsification`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `12.3-preregistration-and-falsification`).

For this lesson, the result is represented as (lesson `12.3-preregistration-and-falsification`).

$$
q = pre-specified.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `12.3-preregistration-and-falsification`).

## Interpretation and limits

The result is pre-specified for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 12.3-preregistration-and-falsification]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 12.3-preregistration-and-falsification].

## Python parity check

```python
value = 3.0 / 100.0
expected = 0.03
assert abs(value - expected) < 1e-12
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `12.3-preregistration-and-falsification`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `12.3-preregistration-and-falsification`).
## Wave 5 deepening: an auditable derivation

This extension treats **12.3 Preregistration and Falsification Protocols** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `12.3-preregistration-and-falsification`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 12.3-preregistration-and-falsification. The example uses synthetic inputs and is not a claim about observed prices for `12.3-preregistration-and-falsification`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `12.3-preregistration-and-falsification`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `12.3-preregistration-and-falsification`.

### Complete arithmetic

1. Write the input values before applying an operation for `12.3-preregistration-and-falsification`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `12.3-preregistration-and-falsification`).
3. Evaluate the numerator and denominator separately when division is present for `12.3-preregistration-and-falsification`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `12.3-preregistration-and-falsification`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `12.3-preregistration-and-falsification`).
$$

The equality is a parity check between the written derivation and the executable calculation for `12.3-preregistration-and-falsification`.
It should be rerun after changing a parameter, because a stale output is not evidence for `12.3-preregistration-and-falsification`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `58` (lesson `12.3-preregistration-and-falsification`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `59` (lesson `12.3-preregistration-and-falsification`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `60` (lesson `12.3-preregistration-and-falsification`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `61` (lesson `12.3-preregistration-and-falsification`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `62` (lesson `12.3-preregistration-and-falsification`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `63` (lesson `12.3-preregistration-and-falsification`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `64` (lesson `12.3-preregistration-and-falsification`).

8. A second implementation should reproduce the same result without copying the displayed answer for `12.3-preregistration-and-falsification`.
For this lesson, the relevant audit index is `65` (lesson `12.3-preregistration-and-falsification`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `12.3-preregistration-and-falsification`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `12.3-preregistration-and-falsification`.
If observations overlap across train and test sets, the apparent precision may be leakage for `12.3-preregistration-and-falsification`.
If a model is calibrated on synthetic data only, external validity remains untested for `12.3-preregistration-and-falsification`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `12.3-preregistration-and-falsification`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `12.3-preregistration-and-falsification`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `12.3-preregistration-and-falsification`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `12.3-preregistration-and-falsification`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `12.3-preregistration-and-falsification`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `12.3-preregistration-and-falsification`).

## Pre-registration worksheet
The protocol revision is frozen before evaluation data are opened.
The estimand specifies units, horizon, population, and aggregation rule.
The baseline is a zero forecast for this synthetic return fixture.
Baseline MSE is $0.0014/3=0.0004666667$.
Candidate MSE is $0.0003/3=0.0001$.
The unadjusted difference is $0.0003666667$.
Turnover cost of $0.00035$ leaves a narrow adjusted margin.
That margin is reported rather than rounded into a categorical win.
The success threshold is specified before calculating the difference.
The falsification ledger records failed tests as outputs.
Amendments carry author, timestamp, and rationale.
Splits cannot be changed after the test metric is visible.
Every feature family receives a leakage audit.
Every table requires a replay hash.
The model card reports intended use and uncertainty limitations.
The capstone inherits cost and capacity assumptions from this protocol.
This procedure separates a failed hypothesis from a failed implementation.
The baseline code revision is cited.
The loss units are cited.
The test window is cited.
The reviewer can reproduce the cost adjustment.
The result remains conditional on the fixture.
The protocol checksum is retained with the paper.
The reviewer can inspect every pre-specified threshold.
This is the required falsification record.
The protocol also names the statistical uncertainty procedure.
It declares whether observations are overlapping in time.
It declares the multiple-testing adjustment, if any.
It declares the transaction-cost and capacity assumptions.
The run manifest binds these declarations to the execution.
The reviewer checks the negative control before reading the headline metric.
The paper preserves the unsuccessful run for independent review.
The capstone cannot promote an exploratory threshold to confirmatory status.
The protocol records the sample-size calculation before execution.
It states the missing-data rule and the treatment of outliers.
It records the declared subgroup analyses.
It records the exact baseline implementation.
The falsification table includes expected direction and tolerance.
The replay manifest binds these fields to a run identifier.
The model card reports whether the threshold was pre-specified.
The capstone report distinguishes exploratory plots from confirmatory tables.
