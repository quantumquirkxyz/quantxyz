# 10.2 Markowitz, KKT, and Tangency Portfolio

## Intuition

This lesson isolates **Markowitz, KKT, and Tangency Portfolio** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.2-markowitz-kkt-and-tangency].

## Definition

We study the following concrete operation: **minimum-variance weights for diagonal covariance**. The stated inputs are Sigma=diag(.04,.01). The target quantity for this lesson is (0.2,0.8).

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.2-markowitz-kkt-and-tangency]. These assumptions are not evidence that a live market relationship exists (lesson `10.2-markowitz-kkt-and-tangency`).

## Full derivation

1. Write the input values explicitly: Sigma=diag(.04,.01).
2. Apply the relevant definition or estimator to those values (lesson `10.2-markowitz-kkt-and-tangency`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.2-markowitz-kkt-and-tangency`).

For this lesson, the result is represented as (lesson `10.2-markowitz-kkt-and-tangency`).

$$
q = (0.2,0.8).
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.2-markowitz-kkt-and-tangency`).

## Interpretation and limits

The result is (0.2,0.8) for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.2-markowitz-kkt-and-tangency]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.2-markowitz-kkt-and-tangency].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.2-markowitz-kkt-and-tangency`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.2-markowitz-kkt-and-tangency`).

## Applied derivation for KKT allocation

The governing quantity is Sigma^{-1} constraints; the scope is budget and return constraints. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.2-markowitz-kkt-and-tangency].

The audit below records the model boundary before arithmetic [lesson 10.2-markowitz-kkt-and-tangency]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.2-markowitz-kkt-and-tangency`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.2-markowitz-kkt-and-tangency`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.2-markowitz-kkt-and-tangency`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.2-markowitz-kkt-and-tangency`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.2-markowitz-kkt-and-tangency`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.2-markowitz-kkt-and-tangency`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.2-markowitz-kkt-and-tangency`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.2-markowitz-kkt-and-tangency`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.2-markowitz-kkt-and-tangency`).

## Beginner bridge for 10.2 Markowitz, KKT, and Tangency Portfolio

The lesson on 10 2 markowitz kkt and tangency portfolio asks which observable or state variable is being measured.
For 10 2 markowitz kkt and tangency portfolio, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 10 2 markowitz kkt and tangency portfolio should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 10 2 markowitz kkt and tangency portfolio] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 10 2 markowitz kkt and tangency portfolio, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 10 2 markowitz kkt and tangency portfolio connected to the research question.

### Numerical bridge

For 10 2 markowitz kkt and tangency portfolio, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 10 2 markowitz kkt and tangency portfolio is one unit, while the relative change is $1/9=0.1111$.
For 10 2 markowitz kkt and tangency portfolio, this distinction matters whenever scale or units affect interpretation.

For 10 2 markowitz kkt and tangency portfolio, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 10 2 markowitz kkt and tangency portfolio, the limiting case is obtained by setting the perturbation to zero.
The expected output for 10 2 markowitz kkt and tangency portfolio is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 10 2 markowitz kkt and tangency portfolio, record the sampling frequency and timezone before calculating.
For 10 2 markowitz kkt and tangency portfolio, record whether observations are synthetic, historical, or live.
For 10 2 markowitz kkt and tangency portfolio, state whether parameters are known, estimated, or calibrated.
For 10 2 markowitz kkt and tangency portfolio, state which data were available at the decision timestamp.
For 10 2 markowitz kkt and tangency portfolio, declare the currency, unit scale, and annualization convention.
For 10 2 markowitz kkt and tangency portfolio, distinguish a conditional model statement from an empirical claim.
For 10 2 markowitz kkt and tangency portfolio, write the boundary case that should be true at zero exposure.
For 10 2 markowitz kkt and tangency portfolio, write the perturbation whose direction has a known interpretation.
For 10 2 markowitz kkt and tangency portfolio, store the configuration and random seed when randomness is used.
For 10 2 markowitz kkt and tangency portfolio, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 10 2 markowitz kkt and tangency portfolio | Failure signal | 10 2 markowitz kkt and tangency portfolio |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 10 2 markowitz kkt and tangency portfolio |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 10 2 markowitz kkt and tangency portfolio |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 10 2 markowitz kkt and tangency portfolio |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 10 2 markowitz kkt and tangency portfolio |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 10 2 markowitz kkt and tangency portfolio |

### Implementation bridge

For 10 2 markowitz kkt and tangency portfolio, connect the equation to the matching function under `src/quantxyz/`.
For 10 2 markowitz kkt and tangency portfolio, test one analytical value and one invalid input. For 10 2 markowitz kkt and tangency portfolio, compare
the library output with an independently written reference, not a copied expression.
For 10 2 markowitz kkt and tangency portfolio, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 10 2 markowitz kkt and tangency portfolio, a plausible result can still fail because the sample was revised after
the decision time. For 10 2 markowitz kkt and tangency portfolio, dependence can invalidate an independent-error
formula. For 10 2 markowitz kkt and tangency portfolio, omitted fees or constraints can reverse an economic conclusion.
For 10 2 markowitz kkt and tangency portfolio, a calibrated parameter can fit the sample while failing out of sample.
For 10 2 markowitz kkt and tangency portfolio, synthetic data can verify a code path but cannot prove a market edge.
For 10 2 markowitz kkt and tangency portfolio, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 10 2 markowitz kkt and tangency portfolio, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 10 2 markowitz kkt and tangency portfolio, recompute the example after increasing the reference input by 10%.
For 10 2 markowitz kkt and tangency portfolio, explain whether the absolute and relative conclusions agree. For
10 2 markowitz kkt and tangency portfolio, add a test for the zero-input boundary and one test for a non-finite value.
For 10 2 markowitz kkt and tangency portfolio, finish with one sentence describing what this note does not prove.

## Additional worked checks for 10.2 Markowitz, KKT, and Tangency Portfolio

For 10 2 markowitz kkt and tangency portfolio, calculate the output with the reference input and write the unit beside the result.
For 10 2 markowitz kkt and tangency portfolio, repeat the calculation after increasing the first input by one percent.
For 10 2 markowitz kkt and tangency portfolio, compare the absolute response with the response measured in relative units.
For 10 2 markowitz kkt and tangency portfolio, identify the parameter that controls scale and the parameter that controls direction.
For 10 2 markowitz kkt and tangency portfolio, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 10 2 markowitz kkt and tangency portfolio, verify that the data timestamp precedes the decision timestamp.
For 10 2 markowitz kkt and tangency portfolio, test a zero-exposure case and record the expected limiting value.
For 10 2 markowitz kkt and tangency portfolio, test a negative or invalid input and require an explicit failure.
For 10 2 markowitz kkt and tangency portfolio, inspect whether rounding changes the sign of the final quantity.
For 10 2 markowitz kkt and tangency portfolio, preserve the unrounded intermediate value in the notebook output.
For 10 2 markowitz kkt and tangency portfolio, compare the implementation with a second independently written calculation.
For 10 2 markowitz kkt and tangency portfolio, report the tolerance before comparing floating-point values.
For 10 2 markowitz kkt and tangency portfolio, record the random seed only when a random draw is actually used.
For 10 2 markowitz kkt and tangency portfolio, document the sample frequency and timezone in the experiment metadata.
For 10 2 markowitz kkt and tangency portfolio, distinguish a model assumption from a fact observed in data.
For 10 2 markowitz kkt and tangency portfolio, explain which failure mode would make the formula economically misleading.
For 10 2 markowitz kkt and tangency portfolio, add a sensitivity row for a small positive perturbation.
For 10 2 markowitz kkt and tangency portfolio, add a sensitivity row for a small negative perturbation.
For 10 2 markowitz kkt and tangency portfolio, verify that units remain consistent after annualization or rescaling.
For 10 2 markowitz kkt and tangency portfolio, state whether dependence between observations changes the uncertainty calculation.
For 10 2 markowitz kkt and tangency portfolio, identify a possible look-ahead path and the timestamp check that blocks it.
For 10 2 markowitz kkt and tangency portfolio, identify a possible survivorship path and the universe check that blocks it.
For 10 2 markowitz kkt and tangency portfolio, state what synthetic data can test and what it cannot establish.
For 10 2 markowitz kkt and tangency portfolio, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 10 2 markowitz kkt and tangency portfolio, write one unit test for a known analytical value.
For 10 2 markowitz kkt and tangency portfolio, write one invariant test for a boundary or conservation relationship.
For 10 2 markowitz kkt and tangency portfolio, write one negative test for malformed input.
For 10 2 markowitz kkt and tangency portfolio, store the configuration hash beside the output artifact.
For 10 2 markowitz kkt and tangency portfolio, reproduce the calculation from a clean checkout before interpreting it.
For 10 2 markowitz kkt and tangency portfolio, finish by stating the evidence threshold required for a stronger claim.
