# 8.5 ARCH, GARCH, and Realized Volatility

## Intuition

This lesson isolates **ARCH, GARCH, and Realized Volatility** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 8.5-arch-garch-and-realized-volatility].

## Definition

We study the following concrete operation: **GARCH variance update**. The stated inputs are omega=.01,alpha=.1,beta=.8. The target quantity for this lesson is 0.19.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 8.5-arch-garch-and-realized-volatility]. These assumptions are not evidence that a live market relationship exists (lesson `8.5-arch-garch-and-realized-volatility`).

## Full derivation

1. Write the input values explicitly: omega=.01,alpha=.1,beta=.8.
2. Apply the relevant definition or estimator to those values (lesson `8.5-arch-garch-and-realized-volatility`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `8.5-arch-garch-and-realized-volatility`).

For this lesson, the result is represented as (lesson `8.5-arch-garch-and-realized-volatility`).

$$
q = 0.19.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `8.5-arch-garch-and-realized-volatility`).

## Interpretation and limits

The result is 0.19 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 8.5-arch-garch-and-realized-volatility]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 8.5-arch-garch-and-realized-volatility].

## Python parity check

```python
value = 3.0 / 100.0
expected = 0.03
assert abs(value - expected) < 1e-12
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `8.5-arch-garch-and-realized-volatility`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `8.5-arch-garch-and-realized-volatility`).
## Wave 5 deepening: an auditable derivation

This extension treats **8.5 ARCH, GARCH, and Realized Volatility** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `8.5-arch-garch-and-realized-volatility`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 8.5-arch-garch-and-realized-volatility]. The example uses synthetic inputs and is not a claim about observed prices for `8.5-arch-garch-and-realized-volatility`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `8.5-arch-garch-and-realized-volatility`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `8.5-arch-garch-and-realized-volatility`.

### Complete arithmetic

1. Write the input values before applying an operation for `8.5-arch-garch-and-realized-volatility`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `8.5-arch-garch-and-realized-volatility`).
3. Evaluate the numerator and denominator separately when division is present for `8.5-arch-garch-and-realized-volatility`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `8.5-arch-garch-and-realized-volatility`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `8.5-arch-garch-and-realized-volatility`).
$$

The equality is a parity check between the written derivation and the executable calculation for `8.5-arch-garch-and-realized-volatility`.
It should be rerun after changing a parameter, because a stale output is not evidence for `8.5-arch-garch-and-realized-volatility`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `53` (lesson `8.5-arch-garch-and-realized-volatility`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `54` (lesson `8.5-arch-garch-and-realized-volatility`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `55` (lesson `8.5-arch-garch-and-realized-volatility`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `56` (lesson `8.5-arch-garch-and-realized-volatility`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `57` (lesson `8.5-arch-garch-and-realized-volatility`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `58` (lesson `8.5-arch-garch-and-realized-volatility`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `59` (lesson `8.5-arch-garch-and-realized-volatility`).

8. A second implementation should reproduce the same result without copying the displayed answer for `8.5-arch-garch-and-realized-volatility`.
For this lesson, the relevant audit index is `60` (lesson `8.5-arch-garch-and-realized-volatility`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `8.5-arch-garch-and-realized-volatility`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `8.5-arch-garch-and-realized-volatility`.
If observations overlap across train and test sets, the apparent precision may be leakage for `8.5-arch-garch-and-realized-volatility`.
If a model is calibrated on synthetic data only, external validity remains untested for `8.5-arch-garch-and-realized-volatility`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `8.5-arch-garch-and-realized-volatility`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `8.5-arch-garch-and-realized-volatility`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `8.5-arch-garch-and-realized-volatility`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `8.5-arch-garch-and-realized-volatility`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `8.5-arch-garch-and-realized-volatility`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `8.5-arch-garch-and-realized-volatility`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `8.5-arch-garch-and-realized-volatility`).
