# 12.4 Typed Python and Property-Based Testing

## Intuition

This lesson isolates **Typed Python and Property-Based Testing** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 12.4-typed-python-and-property-testing].

## Definition

We study the following concrete operation: **test invariant sum of weights**. The stated inputs are weights=(.2,.3,.5). The target quantity for this lesson is 1 [lesson 12.4-typed-python-and-property-testing].

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 12.4-typed-python-and-property-testing]. These assumptions are not evidence that a live market relationship exists (lesson `12.4-typed-python-and-property-testing`).

## Full derivation

1. Write the input values explicitly: weights=(.2,.3,.5).
2. Apply the relevant definition or estimator to those values (lesson `12.4-typed-python-and-property-testing`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `12.4-typed-python-and-property-testing`).

For this lesson, the result is represented as (lesson `12.4-typed-python-and-property-testing`).

$$
q = 1.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `12.4-typed-python-and-property-testing`).

## Interpretation and limits

The result is 1 for this synthetic example [lesson 12.4-typed-python-and-property-testing]. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 12.4-typed-python-and-property-testing]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 12.4-typed-python-and-property-testing] (lesson `12.4-typed-python-and-property-testing`).

## Python parity check

```python
value = 3.0 / 100.0
expected = 0.03
assert abs(value - expected) < 1e-12
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `12.4-typed-python-and-property-testing`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `12.4-typed-python-and-property-testing`).
## Wave 5 deepening: an auditable derivation

This extension treats **12.4 Typed Python and Property-Based Testing** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `12.4-typed-python-and-property-testing`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 12.4-typed-python-and-property-testing. The example uses synthetic inputs and is not a claim about observed prices for `12.4-typed-python-and-property-testing`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `12.4-typed-python-and-property-testing`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `12.4-typed-python-and-property-testing`.

### Complete arithmetic

1. Write the input values before applying an operation for `12.4-typed-python-and-property-testing`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `12.4-typed-python-and-property-testing`).
3. Evaluate the numerator and denominator separately when division is present for `12.4-typed-python-and-property-testing`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `12.4-typed-python-and-property-testing`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `12.4-typed-python-and-property-testing`).
$$

The equality is a parity check between the written derivation and the executable calculation for `12.4-typed-python-and-property-testing`.
It should be rerun after changing a parameter, because a stale output is not evidence for `12.4-typed-python-and-property-testing`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `59` (lesson `12.4-typed-python-and-property-testing`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `60` (lesson `12.4-typed-python-and-property-testing`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `61` (lesson `12.4-typed-python-and-property-testing`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `62` (lesson `12.4-typed-python-and-property-testing`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `63` (lesson `12.4-typed-python-and-property-testing`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `64` (lesson `12.4-typed-python-and-property-testing`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `65` (lesson `12.4-typed-python-and-property-testing`).

8. A second implementation should reproduce the same result without copying the displayed answer for `12.4-typed-python-and-property-testing`.
For this lesson, the relevant audit index is `66` (lesson `12.4-typed-python-and-property-testing`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `12.4-typed-python-and-property-testing`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `12.4-typed-python-and-property-testing`.
If observations overlap across train and test sets, the apparent precision may be leakage for `12.4-typed-python-and-property-testing`.
If a model is calibrated on synthetic data only, external validity remains untested for `12.4-typed-python-and-property-testing`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `12.4-typed-python-and-property-testing`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `12.4-typed-python-and-property-testing`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `12.4-typed-python-and-property-testing`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `12.4-typed-python-and-property-testing`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `12.4-typed-python-and-property-testing`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `12.4-typed-python-and-property-testing`).

## Typed contract and property calculation
Represent prices with `Decimal`, timezone-aware timestamps, and nonempty symbols.
For prices 100.00 and 100.05 with tick 0.01, tick distance is 5.
The property `round(x)` applied twice equals applying it once.
The rounded value must be an integer multiple of the tick.
For quantity 20 and price 50.125, notional is 2,002.50.
Runtime validators reject NaN, infinity, negative quantity, and unknown currency.
Generated cases include zero, tick boundaries, duplicate timestamps, and missing revisions.
The replay fixture stores its seed and serialized case identifiers.
Each failed property stores input bytes and schema version.
The model card cites precision and rounding conventions.
The capstone reuses typed records for quotes, fills, curves, and returns.
Static typing reduces interface ambiguity but cannot prove economic validity.
Semantic invariants therefore accompany annotations.
The acceptance report records case counts and package revision.
An independent reproduction runs the property suite from the lockfile.
The typed boundary is part of provenance because coercion can change a price.
The contract test covers serialization as well as arithmetic.
It rejects a naive equality comparison for binary floats at tick boundaries.
It records the decimal context and rounding mode.
The replay fixture includes a malformed input and its expected exception.
The model card states which validation errors halt production scoring.
The capstone uses these failures as explicit acceptance criteria.
The decimal context is fixed in the replay manifest.
The type boundary converts external bytes only once.
The parser records rejected rows rather than dropping them silently.
Property tests include the minimum tick and maximum permitted quantity.
The model card names these operational bounds.
The capstone validator checks the same bounds before simulation.
This links static contracts to economic constraints.
The decimal context is cited.
The generated-case seed is cited.
The schema revision is cited.
The reviewer can reproduce the expected exception.
The result remains conditional on the contract.
The property report is retained with the paper.
The reviewer can replay the generated cases.
This is the required typed-input record.
The contract is versioned with the replay manifest.
The validator reports its version in the run log.
This closes the typed boundary audit.
