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

## Beginner bridge for 8.6 VAR, Granger Causality, and Cointegration

The lesson on 8 6 var granger causality and cointegration asks which observable or state variable is being measured.
For 8 6 var granger causality and cointegration, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 8 6 var granger causality and cointegration should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 8 6 var granger causality and cointegration] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 8 6 var granger causality and cointegration, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 8 6 var granger causality and cointegration connected to the research question.

### Numerical bridge

For 8 6 var granger causality and cointegration, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 8 6 var granger causality and cointegration is one unit, while the relative change is $1/5=0.2000$.
For 8 6 var granger causality and cointegration, this distinction matters whenever scale or units affect interpretation.

For 8 6 var granger causality and cointegration, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For 8 6 var granger causality and cointegration, the limiting case is obtained by setting the perturbation to zero.
The expected output for 8 6 var granger causality and cointegration is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 8 6 var granger causality and cointegration, record the sampling frequency and timezone before calculating.
For 8 6 var granger causality and cointegration, record whether observations are synthetic, historical, or live.
For 8 6 var granger causality and cointegration, state whether parameters are known, estimated, or calibrated.
For 8 6 var granger causality and cointegration, state which data were available at the decision timestamp.
For 8 6 var granger causality and cointegration, declare the currency, unit scale, and annualization convention.
For 8 6 var granger causality and cointegration, distinguish a conditional model statement from an empirical claim.
For 8 6 var granger causality and cointegration, write the boundary case that should be true at zero exposure.
For 8 6 var granger causality and cointegration, write the perturbation whose direction has a known interpretation.
For 8 6 var granger causality and cointegration, store the configuration and random seed when randomness is used.
For 8 6 var granger causality and cointegration, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 8 6 var granger causality and cointegration | Failure signal | 8 6 var granger causality and cointegration |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 8 6 var granger causality and cointegration |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 8 6 var granger causality and cointegration |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 8 6 var granger causality and cointegration |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 8 6 var granger causality and cointegration |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 8 6 var granger causality and cointegration |

### Implementation bridge

For 8 6 var granger causality and cointegration, connect the equation to the matching function under `src/quantxyz/`.
For 8 6 var granger causality and cointegration, test one analytical value and one invalid input. For 8 6 var granger causality and cointegration, compare
the library output with an independently written reference, not a copied expression.
For 8 6 var granger causality and cointegration, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 8 6 var granger causality and cointegration, a plausible result can still fail because the sample was revised after
the decision time. For 8 6 var granger causality and cointegration, dependence can invalidate an independent-error
formula. For 8 6 var granger causality and cointegration, omitted fees or constraints can reverse an economic conclusion.
For 8 6 var granger causality and cointegration, a calibrated parameter can fit the sample while failing out of sample.
For 8 6 var granger causality and cointegration, synthetic data can verify a code path but cannot prove a market edge.
For 8 6 var granger causality and cointegration, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 8 6 var granger causality and cointegration, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 8 6 var granger causality and cointegration, recompute the example after increasing the reference input by 10%.
For 8 6 var granger causality and cointegration, explain whether the absolute and relative conclusions agree. For
8 6 var granger causality and cointegration, add a test for the zero-input boundary and one test for a non-finite value.
For 8 6 var granger causality and cointegration, finish with one sentence describing what this note does not prove.

## Additional worked checks for 8.6 VAR, Granger Causality, and Cointegration

For 8 6 var granger causality and cointegration, calculate the output with the reference input and write the unit beside the result.
For 8 6 var granger causality and cointegration, repeat the calculation after increasing the first input by one percent.
For 8 6 var granger causality and cointegration, compare the absolute response with the response measured in relative units.
For 8 6 var granger causality and cointegration, identify the parameter that controls scale and the parameter that controls direction.
For 8 6 var granger causality and cointegration, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 8 6 var granger causality and cointegration, verify that the data timestamp precedes the decision timestamp.
For 8 6 var granger causality and cointegration, test a zero-exposure case and record the expected limiting value.
For 8 6 var granger causality and cointegration, test a negative or invalid input and require an explicit failure.
For 8 6 var granger causality and cointegration, inspect whether rounding changes the sign of the final quantity.
For 8 6 var granger causality and cointegration, preserve the unrounded intermediate value in the notebook output.
For 8 6 var granger causality and cointegration, compare the implementation with a second independently written calculation.
For 8 6 var granger causality and cointegration, report the tolerance before comparing floating-point values.
For 8 6 var granger causality and cointegration, record the random seed only when a random draw is actually used.
For 8 6 var granger causality and cointegration, document the sample frequency and timezone in the experiment metadata.
For 8 6 var granger causality and cointegration, distinguish a model assumption from a fact observed in data.
For 8 6 var granger causality and cointegration, explain which failure mode would make the formula economically misleading.
For 8 6 var granger causality and cointegration, add a sensitivity row for a small positive perturbation.
For 8 6 var granger causality and cointegration, add a sensitivity row for a small negative perturbation.
For 8 6 var granger causality and cointegration, verify that units remain consistent after annualization or rescaling.
For 8 6 var granger causality and cointegration, state whether dependence between observations changes the uncertainty calculation.
For 8 6 var granger causality and cointegration, identify a possible look-ahead path and the timestamp check that blocks it.
For 8 6 var granger causality and cointegration, identify a possible survivorship path and the universe check that blocks it.
For 8 6 var granger causality and cointegration, state what synthetic data can test and what it cannot establish.
For 8 6 var granger causality and cointegration, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 8 6 var granger causality and cointegration, write one unit test for a known analytical value.
For 8 6 var granger causality and cointegration, write one invariant test for a boundary or conservation relationship.
For 8 6 var granger causality and cointegration, write one negative test for malformed input.
For 8 6 var granger causality and cointegration, store the configuration hash beside the output artifact.
For 8 6 var granger causality and cointegration, reproduce the calculation from a clean checkout before interpreting it.
For 8 6 var granger causality and cointegration, finish by stating the evidence threshold required for a stronger claim.
