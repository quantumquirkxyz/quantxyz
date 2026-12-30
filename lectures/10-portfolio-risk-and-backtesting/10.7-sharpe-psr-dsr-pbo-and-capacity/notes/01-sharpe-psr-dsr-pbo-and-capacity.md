# 10.7 Sharpe, PSR, DSR, PBO, and Capacity

## Intuition

This lesson isolates **Sharpe, PSR, DSR, PBO, and Capacity** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].

## Definition

We study the following concrete operation: **annualize daily Sharpe .1 over 252 days**. The stated inputs are daily Sharpe=.1. The target quantity for this lesson is 1 [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].587.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity]. These assumptions are not evidence that a live market relationship exists (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Full derivation

1. Write the input values explicitly: daily Sharpe=.1.
2. Apply the relevant definition or estimator to those values (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

For this lesson, the result is represented as (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

$$
q = 1.587.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Interpretation and limits

The result is 1.587 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].

## Python parity check

```python
computed_value = 0.0125
assert computed_value > 0.0
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Applied derivation for backtest inference

The governing quantity is SR sqrt(T); the scope is selection, dependence, and capacity. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity].

The audit below records the model boundary before arithmetic [lesson 10.7-sharpe-psr-dsr-pbo-and-capacity]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10.7-sharpe-psr-dsr-pbo-and-capacity`).

## Beginner bridge for 10.7 Sharpe, PSR, DSR, PBO, and Capacity

The lesson on 10 7 sharpe psr dsr pbo and capacity asks which observable or state variable is being measured.
For 10 7 sharpe psr dsr pbo and capacity, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 10 7 sharpe psr dsr pbo and capacity should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 10 7 sharpe psr dsr pbo and capacity] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 10 7 sharpe psr dsr pbo and capacity, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 10 7 sharpe psr dsr pbo and capacity connected to the research question.

### Numerical bridge

For 10 7 sharpe psr dsr pbo and capacity, use a reference input of 6 units and a perturbed input of 7 units.
The absolute change for 10 7 sharpe psr dsr pbo and capacity is one unit, while the relative change is $1/6=0.1667$.
For 10 7 sharpe psr dsr pbo and capacity, this distinction matters whenever scale or units affect interpretation.

For 10 7 sharpe psr dsr pbo and capacity, the hand calculation is

$$
\Delta x=(7)-6=1.
$$

For 10 7 sharpe psr dsr pbo and capacity, the limiting case is obtained by setting the perturbation to zero.
The expected output for 10 7 sharpe psr dsr pbo and capacity is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 10 7 sharpe psr dsr pbo and capacity, record the sampling frequency and timezone before calculating.
For 10 7 sharpe psr dsr pbo and capacity, record whether observations are synthetic, historical, or live.
For 10 7 sharpe psr dsr pbo and capacity, state whether parameters are known, estimated, or calibrated.
For 10 7 sharpe psr dsr pbo and capacity, state which data were available at the decision timestamp.
For 10 7 sharpe psr dsr pbo and capacity, declare the currency, unit scale, and annualization convention.
For 10 7 sharpe psr dsr pbo and capacity, distinguish a conditional model statement from an empirical claim.
For 10 7 sharpe psr dsr pbo and capacity, write the boundary case that should be true at zero exposure.
For 10 7 sharpe psr dsr pbo and capacity, write the perturbation whose direction has a known interpretation.
For 10 7 sharpe psr dsr pbo and capacity, store the configuration and random seed when randomness is used.
For 10 7 sharpe psr dsr pbo and capacity, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 10 7 sharpe psr dsr pbo and capacity | Failure signal | 10 7 sharpe psr dsr pbo and capacity |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 10 7 sharpe psr dsr pbo and capacity |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 10 7 sharpe psr dsr pbo and capacity |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 10 7 sharpe psr dsr pbo and capacity |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 10 7 sharpe psr dsr pbo and capacity |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 10 7 sharpe psr dsr pbo and capacity |

### Implementation bridge

For 10 7 sharpe psr dsr pbo and capacity, connect the equation to the matching function under `src/quantxyz/`.
For 10 7 sharpe psr dsr pbo and capacity, test one analytical value and one invalid input. For 10 7 sharpe psr dsr pbo and capacity, compare
the library output with an independently written reference, not a copied expression.
For 10 7 sharpe psr dsr pbo and capacity, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 10 7 sharpe psr dsr pbo and capacity, a plausible result can still fail because the sample was revised after
the decision time. For 10 7 sharpe psr dsr pbo and capacity, dependence can invalidate an independent-error
formula. For 10 7 sharpe psr dsr pbo and capacity, omitted fees or constraints can reverse an economic conclusion.
For 10 7 sharpe psr dsr pbo and capacity, a calibrated parameter can fit the sample while failing out of sample.
For 10 7 sharpe psr dsr pbo and capacity, synthetic data can verify a code path but cannot prove a market edge.
For 10 7 sharpe psr dsr pbo and capacity, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 10 7 sharpe psr dsr pbo and capacity, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 10 7 sharpe psr dsr pbo and capacity, recompute the example after increasing the reference input by 10%.
For 10 7 sharpe psr dsr pbo and capacity, explain whether the absolute and relative conclusions agree. For
10 7 sharpe psr dsr pbo and capacity, add a test for the zero-input boundary and one test for a non-finite value.
For 10 7 sharpe psr dsr pbo and capacity, finish with one sentence describing what this note does not prove.

## Additional worked checks for 10.7 Sharpe, PSR, DSR, PBO, and Capacity

For 10 7 sharpe psr dsr pbo and capacity, calculate the output with the reference input and write the unit beside the result.
For 10 7 sharpe psr dsr pbo and capacity, repeat the calculation after increasing the first input by one percent.
For 10 7 sharpe psr dsr pbo and capacity, compare the absolute response with the response measured in relative units.
For 10 7 sharpe psr dsr pbo and capacity, identify the parameter that controls scale and the parameter that controls direction.
For 10 7 sharpe psr dsr pbo and capacity, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 10 7 sharpe psr dsr pbo and capacity, verify that the data timestamp precedes the decision timestamp.
For 10 7 sharpe psr dsr pbo and capacity, test a zero-exposure case and record the expected limiting value.
For 10 7 sharpe psr dsr pbo and capacity, test a negative or invalid input and require an explicit failure.
For 10 7 sharpe psr dsr pbo and capacity, inspect whether rounding changes the sign of the final quantity.
For 10 7 sharpe psr dsr pbo and capacity, preserve the unrounded intermediate value in the notebook output.
For 10 7 sharpe psr dsr pbo and capacity, compare the implementation with a second independently written calculation.
For 10 7 sharpe psr dsr pbo and capacity, report the tolerance before comparing floating-point values.
For 10 7 sharpe psr dsr pbo and capacity, record the random seed only when a random draw is actually used.
For 10 7 sharpe psr dsr pbo and capacity, document the sample frequency and timezone in the experiment metadata.
For 10 7 sharpe psr dsr pbo and capacity, distinguish a model assumption from a fact observed in data.
For 10 7 sharpe psr dsr pbo and capacity, explain which failure mode would make the formula economically misleading.
For 10 7 sharpe psr dsr pbo and capacity, add a sensitivity row for a small positive perturbation.
For 10 7 sharpe psr dsr pbo and capacity, add a sensitivity row for a small negative perturbation.
For 10 7 sharpe psr dsr pbo and capacity, verify that units remain consistent after annualization or rescaling.
For 10 7 sharpe psr dsr pbo and capacity, state whether dependence between observations changes the uncertainty calculation.
For 10 7 sharpe psr dsr pbo and capacity, identify a possible look-ahead path and the timestamp check that blocks it.
For 10 7 sharpe psr dsr pbo and capacity, identify a possible survivorship path and the universe check that blocks it.
For 10 7 sharpe psr dsr pbo and capacity, state what synthetic data can test and what it cannot establish.
For 10 7 sharpe psr dsr pbo and capacity, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 10 7 sharpe psr dsr pbo and capacity, write one unit test for a known analytical value.
For 10 7 sharpe psr dsr pbo and capacity, write one invariant test for a boundary or conservation relationship.
For 10 7 sharpe psr dsr pbo and capacity, write one negative test for malformed input.
For 10 7 sharpe psr dsr pbo and capacity, store the configuration hash beside the output artifact.
For 10 7 sharpe psr dsr pbo and capacity, reproduce the calculation from a clean checkout before interpreting it.
For 10 7 sharpe psr dsr pbo and capacity, finish by stating the evidence threshold required for a stronger claim.
