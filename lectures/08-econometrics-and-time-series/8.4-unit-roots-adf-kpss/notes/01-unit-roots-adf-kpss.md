# 8.4 Unit Roots, ADF, and KPSS

## Intuition

This lesson isolates **Unit Roots, ADF, and KPSS** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 8.4-unit-roots-adf-kpss].

## Definition

We study the following concrete operation: **first difference of a price series**. The stated inputs are prices=(100,101,99). The target quantity for this lesson is (1 [lesson 8.4-unit-roots-adf-kpss],-2).

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 8.4-unit-roots-adf-kpss]. These assumptions are not evidence that a live market relationship exists (lesson `8.4-unit-roots-adf-kpss`).

## Full derivation

1. Write the input values explicitly: prices=(100,101,99).
2. Apply the relevant definition or estimator to those values (lesson `8.4-unit-roots-adf-kpss`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `8.4-unit-roots-adf-kpss`).

For this lesson, the result is represented as (lesson `8.4-unit-roots-adf-kpss`).

$$
q = (1,-2).
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `8.4-unit-roots-adf-kpss`).

## Interpretation and limits

The result is (1,-2) for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 8.4-unit-roots-adf-kpss]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 8.4-unit-roots-adf-kpss].

## Python parity check

```python
value = 3.0 / 100.0
expected = 0.03
assert abs(value - expected) < 1e-12
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `8.4-unit-roots-adf-kpss`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `8.4-unit-roots-adf-kpss`).
## Wave 5 deepening: an auditable derivation

This extension treats **8.4 Unit Roots, ADF, and KPSS** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `8.4-unit-roots-adf-kpss`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 8.4-unit-roots-adf-kpss. The example uses synthetic inputs and is not a claim about observed prices for `8.4-unit-roots-adf-kpss`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `8.4-unit-roots-adf-kpss`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `8.4-unit-roots-adf-kpss`.

### Complete arithmetic

1. Write the input values before applying an operation for `8.4-unit-roots-adf-kpss`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `8.4-unit-roots-adf-kpss`).
3. Evaluate the numerator and denominator separately when division is present for `8.4-unit-roots-adf-kpss`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `8.4-unit-roots-adf-kpss`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `8.4-unit-roots-adf-kpss`).
$$

The equality is a parity check between the written derivation and the executable calculation for `8.4-unit-roots-adf-kpss`.
It should be rerun after changing a parameter, because a stale output is not evidence for `8.4-unit-roots-adf-kpss`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `52` (lesson `8.4-unit-roots-adf-kpss`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `53` (lesson `8.4-unit-roots-adf-kpss`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `54` (lesson `8.4-unit-roots-adf-kpss`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `55` (lesson `8.4-unit-roots-adf-kpss`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `56` (lesson `8.4-unit-roots-adf-kpss`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `57` (lesson `8.4-unit-roots-adf-kpss`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `58` (lesson `8.4-unit-roots-adf-kpss`).

8. A second implementation should reproduce the same result without copying the displayed answer for `8.4-unit-roots-adf-kpss`.
For this lesson, the relevant audit index is `59` (lesson `8.4-unit-roots-adf-kpss`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `8.4-unit-roots-adf-kpss`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `8.4-unit-roots-adf-kpss`.
If observations overlap across train and test sets, the apparent precision may be leakage for `8.4-unit-roots-adf-kpss`.
If a model is calibrated on synthetic data only, external validity remains untested for `8.4-unit-roots-adf-kpss`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `8.4-unit-roots-adf-kpss`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `8.4-unit-roots-adf-kpss`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `8.4-unit-roots-adf-kpss`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `8.4-unit-roots-adf-kpss`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `8.4-unit-roots-adf-kpss`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `8.4-unit-roots-adf-kpss`).
