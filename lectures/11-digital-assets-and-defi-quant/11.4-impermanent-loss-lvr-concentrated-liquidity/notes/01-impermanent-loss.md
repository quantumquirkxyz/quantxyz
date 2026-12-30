# 11.4 Impermanent loss and LVR

## Definition

For a 50/50 constant-product pool and price ratio $p$, pool value relative to
holding both assets is $2\sqrt{p}/(1+p)$. Impermanent loss is therefore

$$IL(p)=\frac{2\sqrt{p}}{1+p}-1.$$

## Complete numbers

If price doubles, $p=2$, $\sqrt{2}=1.41421356$, and

$$IL(2)=\frac{2(1.41421356)}{3}-1=-0.05719096.$$

The pool is $5.719096\%$ below passive holding before fees. This is an
opportunity-cost comparison, not necessarily a realized cash loss.

## Python parity check

```python
from quantxyz.crypto.lvr import impermanent_loss

assert abs(impermanent_loss(2.0) + 0.0571909584) < 1e-9
assert impermanent_loss(1.0) == 0.0
```

## Limitations

Concentrated liquidity makes the inventory path range-dependent. LVR also
depends on the rebalancing benchmark and the price path, not only its endpoint.

## Applied derivation for impermanent loss

The governing quantity is 2 sqrt(p)/(1+p)-1; the scope is inventory and benchmark. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.4-impermanent-loss-lvr-concentrated-liquidity].

The audit below records the model boundary before arithmetic [lesson 11.4-impermanent-loss-lvr-concentrated-liquidity]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.4-impermanent-loss-lvr-concentrated-liquidity`).

## Beginner bridge for 11.4 Impermanent loss and LVR

The lesson on 11 4 impermanent loss and lvr asks which observable or state variable is being measured.
For 11 4 impermanent loss and lvr, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 11 4 impermanent loss and lvr should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 11 4 impermanent loss and lvr] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 11 4 impermanent loss and lvr, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 11 4 impermanent loss and lvr connected to the research question.

### Numerical bridge

For 11 4 impermanent loss and lvr, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 11 4 impermanent loss and lvr is one unit, while the relative change is $1/9=0.1111$.
For 11 4 impermanent loss and lvr, this distinction matters whenever scale or units affect interpretation.

For 11 4 impermanent loss and lvr, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 11 4 impermanent loss and lvr, the limiting case is obtained by setting the perturbation to zero.
The expected output for 11 4 impermanent loss and lvr is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 11 4 impermanent loss and lvr, record the sampling frequency and timezone before calculating.
For 11 4 impermanent loss and lvr, record whether observations are synthetic, historical, or live.
For 11 4 impermanent loss and lvr, state whether parameters are known, estimated, or calibrated.
For 11 4 impermanent loss and lvr, state which data were available at the decision timestamp.
For 11 4 impermanent loss and lvr, declare the currency, unit scale, and annualization convention.
For 11 4 impermanent loss and lvr, distinguish a conditional model statement from an empirical claim.
For 11 4 impermanent loss and lvr, write the boundary case that should be true at zero exposure.
For 11 4 impermanent loss and lvr, write the perturbation whose direction has a known interpretation.
For 11 4 impermanent loss and lvr, store the configuration and random seed when randomness is used.
For 11 4 impermanent loss and lvr, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 11 4 impermanent loss and lvr | Failure signal | 11 4 impermanent loss and lvr |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 11 4 impermanent loss and lvr |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 11 4 impermanent loss and lvr |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 11 4 impermanent loss and lvr |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 11 4 impermanent loss and lvr |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 11 4 impermanent loss and lvr |

### Implementation bridge

For 11 4 impermanent loss and lvr, connect the equation to the matching function under `src/quantxyz/`.
For 11 4 impermanent loss and lvr, test one analytical value and one invalid input. For 11 4 impermanent loss and lvr, compare
the library output with an independently written reference, not a copied expression.
For 11 4 impermanent loss and lvr, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 11 4 impermanent loss and lvr, a plausible result can still fail because the sample was revised after
the decision time. For 11 4 impermanent loss and lvr, dependence can invalidate an independent-error
formula. For 11 4 impermanent loss and lvr, omitted fees or constraints can reverse an economic conclusion.
For 11 4 impermanent loss and lvr, a calibrated parameter can fit the sample while failing out of sample.
For 11 4 impermanent loss and lvr, synthetic data can verify a code path but cannot prove a market edge.
For 11 4 impermanent loss and lvr, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 11 4 impermanent loss and lvr, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 11 4 impermanent loss and lvr, recompute the example after increasing the reference input by 10%.
For 11 4 impermanent loss and lvr, explain whether the absolute and relative conclusions agree. For
11 4 impermanent loss and lvr, add a test for the zero-input boundary and one test for a non-finite value.
For 11 4 impermanent loss and lvr, finish with one sentence describing what this note does not prove.

## Additional worked checks for 11.4 Impermanent loss and LVR

For 11 4 impermanent loss and lvr, calculate the output with the reference input and write the unit beside the result.
For 11 4 impermanent loss and lvr, repeat the calculation after increasing the first input by one percent.
For 11 4 impermanent loss and lvr, compare the absolute response with the response measured in relative units.
For 11 4 impermanent loss and lvr, identify the parameter that controls scale and the parameter that controls direction.
For 11 4 impermanent loss and lvr, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 11 4 impermanent loss and lvr, verify that the data timestamp precedes the decision timestamp.
For 11 4 impermanent loss and lvr, test a zero-exposure case and record the expected limiting value.
For 11 4 impermanent loss and lvr, test a negative or invalid input and require an explicit failure.
For 11 4 impermanent loss and lvr, inspect whether rounding changes the sign of the final quantity.
For 11 4 impermanent loss and lvr, preserve the unrounded intermediate value in the notebook output.
For 11 4 impermanent loss and lvr, compare the implementation with a second independently written calculation.
For 11 4 impermanent loss and lvr, report the tolerance before comparing floating-point values.
For 11 4 impermanent loss and lvr, record the random seed only when a random draw is actually used.
For 11 4 impermanent loss and lvr, document the sample frequency and timezone in the experiment metadata.
For 11 4 impermanent loss and lvr, distinguish a model assumption from a fact observed in data.
For 11 4 impermanent loss and lvr, explain which failure mode would make the formula economically misleading.
For 11 4 impermanent loss and lvr, add a sensitivity row for a small positive perturbation.
For 11 4 impermanent loss and lvr, add a sensitivity row for a small negative perturbation.
For 11 4 impermanent loss and lvr, verify that units remain consistent after annualization or rescaling.
For 11 4 impermanent loss and lvr, state whether dependence between observations changes the uncertainty calculation.
For 11 4 impermanent loss and lvr, identify a possible look-ahead path and the timestamp check that blocks it.
For 11 4 impermanent loss and lvr, identify a possible survivorship path and the universe check that blocks it.
For 11 4 impermanent loss and lvr, state what synthetic data can test and what it cannot establish.
For 11 4 impermanent loss and lvr, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 11 4 impermanent loss and lvr, write one unit test for a known analytical value.
For 11 4 impermanent loss and lvr, write one invariant test for a boundary or conservation relationship.
For 11 4 impermanent loss and lvr, write one negative test for malformed input.
For 11 4 impermanent loss and lvr, store the configuration hash beside the output artifact.
For 11 4 impermanent loss and lvr, reproduce the calculation from a clean checkout before interpreting it.
For 11 4 impermanent loss and lvr, finish by stating the evidence threshold required for a stronger claim.
