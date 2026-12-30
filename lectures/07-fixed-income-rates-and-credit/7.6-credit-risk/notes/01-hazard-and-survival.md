# 7.6 Hazard rates, survival, and a structural default threshold

## Intuition and definition

With a constant hazard rate $h$, survival to time $t$ is

$$S(t)=\Pr(\tau>t)=e^{-ht}.$$

The default probability over $[0,t]$ is $1-S(t)$. A reduced-form model does
not explain why the issuer defaults; it models the arrival intensity.

## Complete numbers

For $h=0.02$ and $t=3$, $ht=0.06$ and $e^{-0.06}=0.94176453$. Thus
$S(3)=94.176453\%$ and the cumulative default probability is
$1-0.94176453=0.05823547$, or $5.823547\%$.

If recovery is $40\%$, a rough expected loss per unit notional is
$0.05823547(1-0.40)=0.03494128$ before discounting and timing effects.

## Python parity check

```python
from math import exp

survival = exp(-0.02 * 3.0)
assert abs(survival - 0.9417645336) < 1e-9
assert abs((1 - survival) * 0.60 - 0.0349412798) < 1e-9
```

## Limitations

Hazard rates, recovery, and discounting are uncertain and may be correlated.
The arithmetic is educational, not a credit opinion.

## Beginner bridge for 7.6 Hazard rates, survival, and a structural default threshold

The lesson on 7 6 hazard rates survival and a structural default threshold asks which observable or state variable is being measured.
For 7 6 hazard rates survival and a structural default threshold, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 7 6 hazard rates survival and a structural default threshold should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 7 6 hazard rates survival and a structural default threshold] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 7 6 hazard rates survival and a structural default threshold, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 7 6 hazard rates survival and a structural default threshold connected to the research question.

### Numerical bridge

For 7 6 hazard rates survival and a structural default threshold, use a reference input of 2 units and a perturbed input of 3 units.
The absolute change for 7 6 hazard rates survival and a structural default threshold is one unit, while the relative change is $1/2=0.5000$.
For 7 6 hazard rates survival and a structural default threshold, this distinction matters whenever scale or units affect interpretation.

For 7 6 hazard rates survival and a structural default threshold, the hand calculation is

$$
\Delta x=(3)-2=1.
$$

For 7 6 hazard rates survival and a structural default threshold, the limiting case is obtained by setting the perturbation to zero.
The expected output for 7 6 hazard rates survival and a structural default threshold is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 7 6 hazard rates survival and a structural default threshold, record the sampling frequency and timezone before calculating.
For 7 6 hazard rates survival and a structural default threshold, record whether observations are synthetic, historical, or live.
For 7 6 hazard rates survival and a structural default threshold, state whether parameters are known, estimated, or calibrated.
For 7 6 hazard rates survival and a structural default threshold, state which data were available at the decision timestamp.
For 7 6 hazard rates survival and a structural default threshold, declare the currency, unit scale, and annualization convention.
For 7 6 hazard rates survival and a structural default threshold, distinguish a conditional model statement from an empirical claim.
For 7 6 hazard rates survival and a structural default threshold, write the boundary case that should be true at zero exposure.
For 7 6 hazard rates survival and a structural default threshold, write the perturbation whose direction has a known interpretation.
For 7 6 hazard rates survival and a structural default threshold, store the configuration and random seed when randomness is used.
For 7 6 hazard rates survival and a structural default threshold, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 7 6 hazard rates survival and a structural default threshold | Failure signal | 7 6 hazard rates survival and a structural default threshold |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 7 6 hazard rates survival and a structural default threshold |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 7 6 hazard rates survival and a structural default threshold |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 7 6 hazard rates survival and a structural default threshold |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 7 6 hazard rates survival and a structural default threshold |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 7 6 hazard rates survival and a structural default threshold |

### Implementation bridge

For 7 6 hazard rates survival and a structural default threshold, connect the equation to the matching function under `src/quantxyz/`.
For 7 6 hazard rates survival and a structural default threshold, test one analytical value and one invalid input. For 7 6 hazard rates survival and a structural default threshold, compare
the library output with an independently written reference, not a copied expression.
For 7 6 hazard rates survival and a structural default threshold, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 7 6 hazard rates survival and a structural default threshold, a plausible result can still fail because the sample was revised after
the decision time. For 7 6 hazard rates survival and a structural default threshold, dependence can invalidate an independent-error
formula. For 7 6 hazard rates survival and a structural default threshold, omitted fees or constraints can reverse an economic conclusion.
For 7 6 hazard rates survival and a structural default threshold, a calibrated parameter can fit the sample while failing out of sample.
For 7 6 hazard rates survival and a structural default threshold, synthetic data can verify a code path but cannot prove a market edge.
For 7 6 hazard rates survival and a structural default threshold, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 7 6 hazard rates survival and a structural default threshold, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 7 6 hazard rates survival and a structural default threshold, recompute the example after increasing the reference input by 10%.
For 7 6 hazard rates survival and a structural default threshold, explain whether the absolute and relative conclusions agree. For
7 6 hazard rates survival and a structural default threshold, add a test for the zero-input boundary and one test for a non-finite value.
For 7 6 hazard rates survival and a structural default threshold, finish with one sentence describing what this note does not prove.

## Additional worked checks for 7.6 Hazard rates, survival, and a structural default threshold

For 7 6 hazard rates survival and a structural default threshold, calculate the output with the reference input and write the unit beside the result.
For 7 6 hazard rates survival and a structural default threshold, repeat the calculation after increasing the first input by one percent.
For 7 6 hazard rates survival and a structural default threshold, compare the absolute response with the response measured in relative units.
For 7 6 hazard rates survival and a structural default threshold, identify the parameter that controls scale and the parameter that controls direction.
For 7 6 hazard rates survival and a structural default threshold, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 7 6 hazard rates survival and a structural default threshold, verify that the data timestamp precedes the decision timestamp.
For 7 6 hazard rates survival and a structural default threshold, test a zero-exposure case and record the expected limiting value.
For 7 6 hazard rates survival and a structural default threshold, test a negative or invalid input and require an explicit failure.
For 7 6 hazard rates survival and a structural default threshold, inspect whether rounding changes the sign of the final quantity.
For 7 6 hazard rates survival and a structural default threshold, preserve the unrounded intermediate value in the notebook output.
For 7 6 hazard rates survival and a structural default threshold, compare the implementation with a second independently written calculation.
For 7 6 hazard rates survival and a structural default threshold, report the tolerance before comparing floating-point values.
For 7 6 hazard rates survival and a structural default threshold, record the random seed only when a random draw is actually used.
For 7 6 hazard rates survival and a structural default threshold, document the sample frequency and timezone in the experiment metadata.
For 7 6 hazard rates survival and a structural default threshold, distinguish a model assumption from a fact observed in data.
For 7 6 hazard rates survival and a structural default threshold, explain which failure mode would make the formula economically misleading.
For 7 6 hazard rates survival and a structural default threshold, add a sensitivity row for a small positive perturbation.
For 7 6 hazard rates survival and a structural default threshold, add a sensitivity row for a small negative perturbation.
For 7 6 hazard rates survival and a structural default threshold, verify that units remain consistent after annualization or rescaling.
For 7 6 hazard rates survival and a structural default threshold, state whether dependence between observations changes the uncertainty calculation.
For 7 6 hazard rates survival and a structural default threshold, identify a possible look-ahead path and the timestamp check that blocks it.
For 7 6 hazard rates survival and a structural default threshold, identify a possible survivorship path and the universe check that blocks it.
For 7 6 hazard rates survival and a structural default threshold, state what synthetic data can test and what it cannot establish.
For 7 6 hazard rates survival and a structural default threshold, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 7 6 hazard rates survival and a structural default threshold, write one unit test for a known analytical value.
For 7 6 hazard rates survival and a structural default threshold, write one invariant test for a boundary or conservation relationship.
For 7 6 hazard rates survival and a structural default threshold, write one negative test for malformed input.
For 7 6 hazard rates survival and a structural default threshold, store the configuration hash beside the output artifact.
For 7 6 hazard rates survival and a structural default threshold, reproduce the calculation from a clean checkout before interpreting it.
For 7 6 hazard rates survival and a structural default threshold, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 7.6 Hazard rates, survival, and a structural default threshold

1. For 7 6 hazard rates survival and a structural default threshold, define the target before looking at any computed output.
2. For 7 6 hazard rates survival and a structural default threshold, write the input vector and preserve its ordering.
3. For 7 6 hazard rates survival and a structural default threshold, record whether each quantity is a level, return, rate, price, or probability.
4. For 7 6 hazard rates survival and a structural default threshold, state the time unit and the endpoint convention.
5. For 7 6 hazard rates survival and a structural default threshold, separate deterministic arithmetic from random sampling.
6. For 7 6 hazard rates survival and a structural default threshold, use a reference value that can be computed by hand.
7. For 7 6 hazard rates survival and a structural default threshold, calculate the numerator before calculating the denominator.
