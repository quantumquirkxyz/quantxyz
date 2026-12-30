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

## Beginner bridge for 12.4 Typed Python and Property-Based Testing

The lesson on 12 4 typed python and property based testing asks which observable or state variable is being measured.
For 12 4 typed python and property based testing, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 12 4 typed python and property based testing should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 12 4 typed python and property based testing] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 12 4 typed python and property based testing, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 12 4 typed python and property based testing connected to the research question.

### Numerical bridge

For 12 4 typed python and property based testing, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 12 4 typed python and property based testing is one unit, while the relative change is $1/9=0.1111$.
For 12 4 typed python and property based testing, this distinction matters whenever scale or units affect interpretation.

For 12 4 typed python and property based testing, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 12 4 typed python and property based testing, the limiting case is obtained by setting the perturbation to zero.
The expected output for 12 4 typed python and property based testing is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 12 4 typed python and property based testing, record the sampling frequency and timezone before calculating.
For 12 4 typed python and property based testing, record whether observations are synthetic, historical, or live.
For 12 4 typed python and property based testing, state whether parameters are known, estimated, or calibrated.
For 12 4 typed python and property based testing, state which data were available at the decision timestamp.
For 12 4 typed python and property based testing, declare the currency, unit scale, and annualization convention.
For 12 4 typed python and property based testing, distinguish a conditional model statement from an empirical claim.
For 12 4 typed python and property based testing, write the boundary case that should be true at zero exposure.
For 12 4 typed python and property based testing, write the perturbation whose direction has a known interpretation.
For 12 4 typed python and property based testing, store the configuration and random seed when randomness is used.
For 12 4 typed python and property based testing, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 12 4 typed python and property based testing | Failure signal | 12 4 typed python and property based testing |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 12 4 typed python and property based testing |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 12 4 typed python and property based testing |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 12 4 typed python and property based testing |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 12 4 typed python and property based testing |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 12 4 typed python and property based testing |

### Implementation bridge

For 12 4 typed python and property based testing, connect the equation to the matching function under `src/quantxyz/`.
For 12 4 typed python and property based testing, test one analytical value and one invalid input. For 12 4 typed python and property based testing, compare
the library output with an independently written reference, not a copied expression.
For 12 4 typed python and property based testing, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 12 4 typed python and property based testing, a plausible result can still fail because the sample was revised after
the decision time. For 12 4 typed python and property based testing, dependence can invalidate an independent-error
formula. For 12 4 typed python and property based testing, omitted fees or constraints can reverse an economic conclusion.
For 12 4 typed python and property based testing, a calibrated parameter can fit the sample while failing out of sample.
For 12 4 typed python and property based testing, synthetic data can verify a code path but cannot prove a market edge.
For 12 4 typed python and property based testing, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 12 4 typed python and property based testing, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 12 4 typed python and property based testing, recompute the example after increasing the reference input by 10%.
For 12 4 typed python and property based testing, explain whether the absolute and relative conclusions agree. For
12 4 typed python and property based testing, add a test for the zero-input boundary and one test for a non-finite value.
For 12 4 typed python and property based testing, finish with one sentence describing what this note does not prove.

## Additional worked checks for 12.4 Typed Python and Property-Based Testing

For 12 4 typed python and property based testing, calculate the output with the reference input and write the unit beside the result.
For 12 4 typed python and property based testing, repeat the calculation after increasing the first input by one percent.
For 12 4 typed python and property based testing, compare the absolute response with the response measured in relative units.
For 12 4 typed python and property based testing, identify the parameter that controls scale and the parameter that controls direction.
For 12 4 typed python and property based testing, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 12 4 typed python and property based testing, verify that the data timestamp precedes the decision timestamp.
For 12 4 typed python and property based testing, test a zero-exposure case and record the expected limiting value.
For 12 4 typed python and property based testing, test a negative or invalid input and require an explicit failure.
For 12 4 typed python and property based testing, inspect whether rounding changes the sign of the final quantity.
For 12 4 typed python and property based testing, preserve the unrounded intermediate value in the notebook output.
For 12 4 typed python and property based testing, compare the implementation with a second independently written calculation.
For 12 4 typed python and property based testing, report the tolerance before comparing floating-point values.
For 12 4 typed python and property based testing, record the random seed only when a random draw is actually used.
For 12 4 typed python and property based testing, document the sample frequency and timezone in the experiment metadata.
For 12 4 typed python and property based testing, distinguish a model assumption from a fact observed in data.
For 12 4 typed python and property based testing, explain which failure mode would make the formula economically misleading.
For 12 4 typed python and property based testing, add a sensitivity row for a small positive perturbation.
For 12 4 typed python and property based testing, add a sensitivity row for a small negative perturbation.
For 12 4 typed python and property based testing, verify that units remain consistent after annualization or rescaling.
For 12 4 typed python and property based testing, state whether dependence between observations changes the uncertainty calculation.
For 12 4 typed python and property based testing, identify a possible look-ahead path and the timestamp check that blocks it.
For 12 4 typed python and property based testing, identify a possible survivorship path and the universe check that blocks it.
For 12 4 typed python and property based testing, state what synthetic data can test and what it cannot establish.
For 12 4 typed python and property based testing, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 12 4 typed python and property based testing, write one unit test for a known analytical value.
For 12 4 typed python and property based testing, write one invariant test for a boundary or conservation relationship.
For 12 4 typed python and property based testing, write one negative test for malformed input.
For 12 4 typed python and property based testing, store the configuration hash beside the output artifact.
For 12 4 typed python and property based testing, reproduce the calculation from a clean checkout before interpreting it.
For 12 4 typed python and property based testing, finish by stating the evidence threshold required for a stronger claim.
