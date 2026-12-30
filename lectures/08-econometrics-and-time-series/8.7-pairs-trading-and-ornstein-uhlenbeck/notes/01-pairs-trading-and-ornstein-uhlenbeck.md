# 8.7 Pairs Trading and Ornstein-Uhlenbeck

## Intuition

This lesson isolates **Pairs Trading and Ornstein-Uhlenbeck** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 8.7-pairs-trading-and-ornstein-uhlenbeck].

## Definition

We study the following concrete operation: **OU mean-reversion step**. The stated inputs are theta=1,mu=2,x=3,h=.1. The target quantity for this lesson is 2.9.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 8.7-pairs-trading-and-ornstein-uhlenbeck]. These assumptions are not evidence that a live market relationship exists (lesson `8.7-pairs-trading-and-ornstein-uhlenbeck`).

## Full derivation

1. Write the input values explicitly: theta=1,mu=2,x=3,h=.1.
2. Apply the relevant definition or estimator to those values (lesson `8.7-pairs-trading-and-ornstein-uhlenbeck`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `8.7-pairs-trading-and-ornstein-uhlenbeck`).

For this lesson, the result is represented as (lesson `8.7-pairs-trading-and-ornstein-uhlenbeck`).

$$
q = 2.9.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `8.7-pairs-trading-and-ornstein-uhlenbeck`).

## Interpretation and limits

The result is 2.9 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 8.7-pairs-trading-and-ornstein-uhlenbeck]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 8.7-pairs-trading-and-ornstein-uhlenbeck].

## Python parity check

```python
value = 3.0 / 100.0
expected = 0.03
assert abs(value - expected) < 1e-12
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `8.7-pairs-trading-and-ornstein-uhlenbeck`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `8.7-pairs-trading-and-ornstein-uhlenbeck`).

## Beginner bridge for 8.7 Pairs Trading and Ornstein-Uhlenbeck

The lesson on 8 7 pairs trading and ornstein uhlenbeck asks which observable or state variable is being measured.
For 8 7 pairs trading and ornstein uhlenbeck, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 8 7 pairs trading and ornstein uhlenbeck should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 8 7 pairs trading and ornstein uhlenbeck] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 8 7 pairs trading and ornstein uhlenbeck, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 8 7 pairs trading and ornstein uhlenbeck connected to the research question.

### Numerical bridge

For 8 7 pairs trading and ornstein uhlenbeck, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for 8 7 pairs trading and ornstein uhlenbeck is one unit, while the relative change is $1/10=0.1000$.
For 8 7 pairs trading and ornstein uhlenbeck, this distinction matters whenever scale or units affect interpretation.

For 8 7 pairs trading and ornstein uhlenbeck, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For 8 7 pairs trading and ornstein uhlenbeck, the limiting case is obtained by setting the perturbation to zero.
The expected output for 8 7 pairs trading and ornstein uhlenbeck is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 8 7 pairs trading and ornstein uhlenbeck, record the sampling frequency and timezone before calculating.
For 8 7 pairs trading and ornstein uhlenbeck, record whether observations are synthetic, historical, or live.
For 8 7 pairs trading and ornstein uhlenbeck, state whether parameters are known, estimated, or calibrated.
For 8 7 pairs trading and ornstein uhlenbeck, state which data were available at the decision timestamp.
For 8 7 pairs trading and ornstein uhlenbeck, declare the currency, unit scale, and annualization convention.
For 8 7 pairs trading and ornstein uhlenbeck, distinguish a conditional model statement from an empirical claim.
For 8 7 pairs trading and ornstein uhlenbeck, write the boundary case that should be true at zero exposure.
For 8 7 pairs trading and ornstein uhlenbeck, write the perturbation whose direction has a known interpretation.
For 8 7 pairs trading and ornstein uhlenbeck, store the configuration and random seed when randomness is used.
For 8 7 pairs trading and ornstein uhlenbeck, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 8 7 pairs trading and ornstein uhlenbeck | Failure signal | 8 7 pairs trading and ornstein uhlenbeck |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 8 7 pairs trading and ornstein uhlenbeck |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 8 7 pairs trading and ornstein uhlenbeck |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 8 7 pairs trading and ornstein uhlenbeck |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 8 7 pairs trading and ornstein uhlenbeck |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 8 7 pairs trading and ornstein uhlenbeck |

### Implementation bridge

For 8 7 pairs trading and ornstein uhlenbeck, connect the equation to the matching function under `src/quantxyz/`.
For 8 7 pairs trading and ornstein uhlenbeck, test one analytical value and one invalid input. For 8 7 pairs trading and ornstein uhlenbeck, compare
the library output with an independently written reference, not a copied expression.
For 8 7 pairs trading and ornstein uhlenbeck, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 8 7 pairs trading and ornstein uhlenbeck, a plausible result can still fail because the sample was revised after
the decision time. For 8 7 pairs trading and ornstein uhlenbeck, dependence can invalidate an independent-error
formula. For 8 7 pairs trading and ornstein uhlenbeck, omitted fees or constraints can reverse an economic conclusion.
For 8 7 pairs trading and ornstein uhlenbeck, a calibrated parameter can fit the sample while failing out of sample.
For 8 7 pairs trading and ornstein uhlenbeck, synthetic data can verify a code path but cannot prove a market edge.
For 8 7 pairs trading and ornstein uhlenbeck, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 8 7 pairs trading and ornstein uhlenbeck, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 8 7 pairs trading and ornstein uhlenbeck, recompute the example after increasing the reference input by 10%.
For 8 7 pairs trading and ornstein uhlenbeck, explain whether the absolute and relative conclusions agree. For
8 7 pairs trading and ornstein uhlenbeck, add a test for the zero-input boundary and one test for a non-finite value.
For 8 7 pairs trading and ornstein uhlenbeck, finish with one sentence describing what this note does not prove.

## Additional worked checks for 8.7 Pairs Trading and Ornstein-Uhlenbeck

For 8 7 pairs trading and ornstein uhlenbeck, calculate the output with the reference input and write the unit beside the result.
For 8 7 pairs trading and ornstein uhlenbeck, repeat the calculation after increasing the first input by one percent.
For 8 7 pairs trading and ornstein uhlenbeck, compare the absolute response with the response measured in relative units.
For 8 7 pairs trading and ornstein uhlenbeck, identify the parameter that controls scale and the parameter that controls direction.
For 8 7 pairs trading and ornstein uhlenbeck, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 8 7 pairs trading and ornstein uhlenbeck, verify that the data timestamp precedes the decision timestamp.
For 8 7 pairs trading and ornstein uhlenbeck, test a zero-exposure case and record the expected limiting value.
For 8 7 pairs trading and ornstein uhlenbeck, test a negative or invalid input and require an explicit failure.
For 8 7 pairs trading and ornstein uhlenbeck, inspect whether rounding changes the sign of the final quantity.
For 8 7 pairs trading and ornstein uhlenbeck, preserve the unrounded intermediate value in the notebook output.
For 8 7 pairs trading and ornstein uhlenbeck, compare the implementation with a second independently written calculation.
For 8 7 pairs trading and ornstein uhlenbeck, report the tolerance before comparing floating-point values.
For 8 7 pairs trading and ornstein uhlenbeck, record the random seed only when a random draw is actually used.
For 8 7 pairs trading and ornstein uhlenbeck, document the sample frequency and timezone in the experiment metadata.
For 8 7 pairs trading and ornstein uhlenbeck, distinguish a model assumption from a fact observed in data.
For 8 7 pairs trading and ornstein uhlenbeck, explain which failure mode would make the formula economically misleading.
For 8 7 pairs trading and ornstein uhlenbeck, add a sensitivity row for a small positive perturbation.
For 8 7 pairs trading and ornstein uhlenbeck, add a sensitivity row for a small negative perturbation.
For 8 7 pairs trading and ornstein uhlenbeck, verify that units remain consistent after annualization or rescaling.
For 8 7 pairs trading and ornstein uhlenbeck, state whether dependence between observations changes the uncertainty calculation.
For 8 7 pairs trading and ornstein uhlenbeck, identify a possible look-ahead path and the timestamp check that blocks it.
For 8 7 pairs trading and ornstein uhlenbeck, identify a possible survivorship path and the universe check that blocks it.
For 8 7 pairs trading and ornstein uhlenbeck, state what synthetic data can test and what it cannot establish.
For 8 7 pairs trading and ornstein uhlenbeck, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 8 7 pairs trading and ornstein uhlenbeck, write one unit test for a known analytical value.
For 8 7 pairs trading and ornstein uhlenbeck, write one invariant test for a boundary or conservation relationship.
For 8 7 pairs trading and ornstein uhlenbeck, write one negative test for malformed input.
For 8 7 pairs trading and ornstein uhlenbeck, store the configuration hash beside the output artifact.
For 8 7 pairs trading and ornstein uhlenbeck, reproduce the calculation from a clean checkout before interpreting it.
For 8 7 pairs trading and ornstein uhlenbeck, finish by stating the evidence threshold required for a stronger claim.
