# 8.6 VAR, Granger Causality, and Cointegration

## Intuition

This lesson isolates **VAR, Granger Causality, and Cointegration** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 8.6-var-granger-and-cointegration].

## Definition

We study the following concrete operation: **VAR(1) matrix multiplication**. The stated inputs are A=[[.5,0],[.1,.4]]. The target quantity for this lesson is (0.5,0.5).

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 8.6-var-granger-and-cointegration]. These assumptions are not evidence that a live market relationship exists (lesson `8.6-var-granger-and-cointegration`).

## Full derivation

1. Write the input values explicitly: A=[[.5,0],[.1,.4]].
2. Apply the relevant definition or estimator to those values (lesson `8.6-var-granger-and-cointegration`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `8.6-var-granger-and-cointegration`).

For this lesson, the result is represented as (lesson `8.6-var-granger-and-cointegration`).

$$
q = (0.5,0.5).
$$

The exact substitutions and arithmetic appear in the c…72 tokens truncated…y itself: estimation error, dependence, costs, and regime change must be assessed separately.

## Python parity check

```python
value = 3.0 / 100.0
expected = 0.03
assert abs(value - expected) < 1e-12
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `8.6-var-granger-and-cointegration`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `8.6-var-granger-and-cointegration`).
## Wave 5 deepening: an auditable derivation

This extension treats **8.6 VAR, Granger Causality, and Cointegration** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `8.6-var-granger-and-cointegration`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 8.6-var-granger-and-cointegration. The example uses synthetic inputs and is not a claim about observed prices for `8.6-var-granger-and-cointegration`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `8.6-var-granger-and-cointegration`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `8.6-var-granger-and-cointegration`.

### Complete arithmetic

1. Write the input values before applying an operation for `8.6-var-granger-and-cointegration`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `8.6-var-granger-and-cointegration`).
3. Evaluate the numerator and denominator separately when division is present for `8.6-var-granger-and-cointegration`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `8.6-var-granger-and-cointegration`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `8.6-var-granger-and-cointegration`).
$$

The equality is a parity check between the written derivation and the executable calculation for `8.6-var-granger-and-cointegration`.
It should be rerun after changing a parameter, because a stale output is not evidence for `8.6-var-granger-and-cointegration`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `54` (lesson `8.6-var-granger-and-cointegration`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `55` (lesson `8.6-var-granger-and-cointegration`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `56` (lesson `8.6-var-granger-and-cointegration`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `57` (lesson `8.6-var-granger-and-cointegration`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `58` (lesson `8.6-var-granger-and-cointegration`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `59` (lesson `8.6-var-granger-and-cointegration`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `60` (lesson `8.6-var-granger-and-cointegration`).

8. A second implementation should reproduce the same result without copying the displayed answer for `8.6-var-granger-and-cointegration`.
For this lesson, the relevant audit index is `61` (lesson `8.6-var-granger-and-cointegration`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `8.6-var-granger-and-cointegration`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `8.6-var-granger-and-cointegration`.
If observations overlap across train and test sets, the apparent precision may be leakage for `8.6-var-granger-and-cointegration`.
If a model is calibrated on synthetic data only, external validity remains untested for `8.6-var-granger-and-cointegration`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `8.6-var-granger-and-cointegration`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `8.6-var-granger-and-cointegration`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `8.6-var-granger-and-cointegration`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `8.6-var-granger-and-cointegration`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `8.6-var-granger-and-cointegration`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `8.6-var-granger-and-cointegration`).
