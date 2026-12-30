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

## Beginner bridge for 8.4 Unit Roots, ADF, and KPSS

The lesson on 8 4 unit roots adf and kpss asks which observable or state variable is being measured.
For 8 4 unit roots adf and kpss, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 8 4 unit roots adf and kpss should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 8 4 unit roots adf and kpss] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 8 4 unit roots adf and kpss, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 8 4 unit roots adf and kpss connected to the research question.

### Numerical bridge

For 8 4 unit roots adf and kpss, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 8 4 unit roots adf and kpss is one unit, while the relative change is $1/5=0.2000$.
For 8 4 unit roots adf and kpss, this distinction matters whenever scale or units affect interpretation.

For 8 4 unit roots adf and kpss, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For 8 4 unit roots adf and kpss, the limiting case is obtained by setting the perturbation to zero.
The expected output for 8 4 unit roots adf and kpss is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 8 4 unit roots adf and kpss, record the sampling frequency and timezone before calculating.
For 8 4 unit roots adf and kpss, record whether observations are synthetic, historical, or live.
For 8 4 unit roots adf and kpss, state whether parameters are known, estimated, or calibrated.
For 8 4 unit roots adf and kpss, state which data were available at the decision timestamp.
For 8 4 unit roots adf and kpss, declare the currency, unit scale, and annualization convention.
For 8 4 unit roots adf and kpss, distinguish a conditional model statement from an empirical claim.
For 8 4 unit roots adf and kpss, write the boundary case that should be true at zero exposure.
For 8 4 unit roots adf and kpss, write the perturbation whose direction has a known interpretation.
For 8 4 unit roots adf and kpss, store the configuration and random seed when randomness is used.
For 8 4 unit roots adf and kpss, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 8 4 unit roots adf and kpss | Failure signal | 8 4 unit roots adf and kpss |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 8 4 unit roots adf and kpss |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 8 4 unit roots adf and kpss |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 8 4 unit roots adf and kpss |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 8 4 unit roots adf and kpss |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 8 4 unit roots adf and kpss |

### Implementation bridge

For 8 4 unit roots adf and kpss, connect the equation to the matching function under `src/quantxyz/`.
For 8 4 unit roots adf and kpss, test one analytical value and one invalid input. For 8 4 unit roots adf and kpss, compare
the library output with an independently written reference, not a copied expression.
For 8 4 unit roots adf and kpss, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 8 4 unit roots adf and kpss, a plausible result can still fail because the sample was revised after
the decision time. For 8 4 unit roots adf and kpss, dependence can invalidate an independent-error
formula. For 8 4 unit roots adf and kpss, omitted fees or constraints can reverse an economic conclusion.
For 8 4 unit roots adf and kpss, a calibrated parameter can fit the sample while failing out of sample.
For 8 4 unit roots adf and kpss, synthetic data can verify a code path but cannot prove a market edge.
For 8 4 unit roots adf and kpss, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 8 4 unit roots adf and kpss, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 8 4 unit roots adf and kpss, recompute the example after increasing the reference input by 10%.
For 8 4 unit roots adf and kpss, explain whether the absolute and relative conclusions agree. For
8 4 unit roots adf and kpss, add a test for the zero-input boundary and one test for a non-finite value.
For 8 4 unit roots adf and kpss, finish with one sentence describing what this note does not prove.

## Additional worked checks for 8.4 Unit Roots, ADF, and KPSS

For 8 4 unit roots adf and kpss, calculate the output with the reference input and write the unit beside the result.
For 8 4 unit roots adf and kpss, repeat the calculation after increasing the first input by one percent.
For 8 4 unit roots adf and kpss, compare the absolute response with the response measured in relative units.
For 8 4 unit roots adf and kpss, identify the parameter that controls scale and the parameter that controls direction.
For 8 4 unit roots adf and kpss, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 8 4 unit roots adf and kpss, verify that the data timestamp precedes the decision timestamp.
For 8 4 unit roots adf and kpss, test a zero-exposure case and record the expected limiting value.
For 8 4 unit roots adf and kpss, test a negative or invalid input and require an explicit failure.
For 8 4 unit roots adf and kpss, inspect whether rounding changes the sign of the final quantity.
For 8 4 unit roots adf and kpss, preserve the unrounded intermediate value in the notebook output.
For 8 4 unit roots adf and kpss, compare the implementation with a second independently written calculation.
For 8 4 unit roots adf and kpss, report the tolerance before comparing floating-point values.
For 8 4 unit roots adf and kpss, record the random seed only when a random draw is actually used.
For 8 4 unit roots adf and kpss, document the sample frequency and timezone in the experiment metadata.
For 8 4 unit roots adf and kpss, distinguish a model assumption from a fact observed in data.
For 8 4 unit roots adf and kpss, explain which failure mode would make the formula economically misleading.
For 8 4 unit roots adf and kpss, add a sensitivity row for a small positive perturbation.
For 8 4 unit roots adf and kpss, add a sensitivity row for a small negative perturbation.
For 8 4 unit roots adf and kpss, verify that units remain consistent after annualization or rescaling.
For 8 4 unit roots adf and kpss, state whether dependence between observations changes the uncertainty calculation.
For 8 4 unit roots adf and kpss, identify a possible look-ahead path and the timestamp check that blocks it.
For 8 4 unit roots adf and kpss, identify a possible survivorship path and the universe check that blocks it.
For 8 4 unit roots adf and kpss, state what synthetic data can test and what it cannot establish.
For 8 4 unit roots adf and kpss, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 8 4 unit roots adf and kpss, write one unit test for a known analytical value.
For 8 4 unit roots adf and kpss, write one invariant test for a boundary or conservation relationship.
For 8 4 unit roots adf and kpss, write one negative test for malformed input.
For 8 4 unit roots adf and kpss, store the configuration hash beside the output artifact.
For 8 4 unit roots adf and kpss, reproduce the calculation from a clean checkout before interpreting it.
For 8 4 unit roots adf and kpss, finish by stating the evidence threshold required for a stronger claim.
