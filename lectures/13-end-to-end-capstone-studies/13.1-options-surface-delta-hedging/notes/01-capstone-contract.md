# 13.1 Capstone contract: options surface and discrete hedging

## Intuition

The capstone is a chain: specify quotes, calibrate a surface, test arbitrage,
hedge at discrete times, and report hedging error after costs. A chart without
the contract, split, and replay seed is not a research result.

## Definition and numerical target

For a delta-hedged option with portfolio values $V_t$, the hedging error is
$E_T=V_T-\text{payoff}_T$. If simulated terminal errors are $(-1,2,3)$,
the sample mean is $(-1+2+3)/3=4/3=1.333333$ and the mean absolute error is
$(1+2+3)/3=2$.

## Python parity check

```python
import numpy as np

errors = np.array([-1.0, 2.0, 3.0])
assert np.isclose(errors.mean(), 4.0 / 3.0)
assert np.isclose(np.abs(errors).mean(), 2.0)
```

## Limitations

Synthetic option quotes cannot establish live calibration quality. The study
must include bid/ask costs, no-arbitrage diagnostics, and an out-of-sample path.

## Beginner bridge for 13.1 Capstone contract: options surface and discrete hedging

The lesson on 13 1 capstone contract options surface and discrete hedging asks which observable or state variable is being measured.
For 13 1 capstone contract options surface and discrete hedging, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 13 1 capstone contract options surface and discrete hedging should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 13 1 capstone contract options surface and discrete hedging] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 13 1 capstone contract options surface and discrete hedging, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 13 1 capstone contract options surface and discrete hedging connected to the research question.

### Numerical bridge

For 13 1 capstone contract options surface and discrete hedging, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 13 1 capstone contract options surface and discrete hedging is one unit, while the relative change is $1/4=0.2500$.
For 13 1 capstone contract options surface and discrete hedging, this distinction matters whenever scale or units affect interpretation.

For 13 1 capstone contract options surface and discrete hedging, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For 13 1 capstone contract options surface and discrete hedging, the limiting case is obtained by setting the perturbation to zero.
The expected output for 13 1 capstone contract options surface and discrete hedging is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 13 1 capstone contract options surface and discrete hedging, record the sampling frequency and timezone before calculating.
For 13 1 capstone contract options surface and discrete hedging, record whether observations are synthetic, historical, or live.
For 13 1 capstone contract options surface and discrete hedging, state whether parameters are known, estimated, or calibrated.
For 13 1 capstone contract options surface and discrete hedging, state which data were available at the decision timestamp.
For 13 1 capstone contract options surface and discrete hedging, declare the currency, unit scale, and annualization convention.
For 13 1 capstone contract options surface and discrete hedging, distinguish a conditional model statement from an empirical claim.
For 13 1 capstone contract options surface and discrete hedging, write the boundary case that should be true at zero exposure.
For 13 1 capstone contract options surface and discrete hedging, write the perturbation whose direction has a known interpretation.
For 13 1 capstone contract options surface and discrete hedging, store the configuration and random seed when randomness is used.
For 13 1 capstone contract options surface and discrete hedging, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 13 1 capstone contract options surface and discrete hedging | Failure signal | 13 1 capstone contract options surface and discrete hedging |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 13 1 capstone contract options surface and discrete hedging |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 13 1 capstone contract options surface and discrete hedging |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 13 1 capstone contract options surface and discrete hedging |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 13 1 capstone contract options surface and discrete hedging |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 13 1 capstone contract options surface and discrete hedging |

### Implementation bridge

For 13 1 capstone contract options surface and discrete hedging, connect the equation to the matching function under `src/quantxyz/`.
For 13 1 capstone contract options surface and discrete hedging, test one analytical value and one invalid input. For 13 1 capstone contract options surface and discrete hedging, compare
the library output with an independently written reference, not a copied expression.
For 13 1 capstone contract options surface and discrete hedging, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 13 1 capstone contract options surface and discrete hedging, a plausible result can still fail because the sample was revised after
the decision time. For 13 1 capstone contract options surface and discrete hedging, dependence can invalidate an independent-error
formula. For 13 1 capstone contract options surface and discrete hedging, omitted fees or constraints can reverse an economic conclusion.
For 13 1 capstone contract options surface and discrete hedging, a calibrated parameter can fit the sample while failing out of sample.
For 13 1 capstone contract options surface and discrete hedging, synthetic data can verify a code path but cannot prove a market edge.
For 13 1 capstone contract options surface and discrete hedging, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 13 1 capstone contract options surface and discrete hedging, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 13 1 capstone contract options surface and discrete hedging, recompute the example after increasing the reference input by 10%.
For 13 1 capstone contract options surface and discrete hedging, explain whether the absolute and relative conclusions agree. For
13 1 capstone contract options surface and discrete hedging, add a test for the zero-input boundary and one test for a non-finite value.
For 13 1 capstone contract options surface and discrete hedging, finish with one sentence describing what this note does not prove.

## Additional worked checks for 13.1 Capstone contract: options surface and discrete hedging

For 13 1 capstone contract options surface and discrete hedging, calculate the output with the reference input and write the unit beside the result.
For 13 1 capstone contract options surface and discrete hedging, repeat the calculation after increasing the first input by one percent.
For 13 1 capstone contract options surface and discrete hedging, compare the absolute response with the response measured in relative units.
For 13 1 capstone contract options surface and discrete hedging, identify the parameter that controls scale and the parameter that controls direction.
For 13 1 capstone contract options surface and discrete hedging, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 13 1 capstone contract options surface and discrete hedging, verify that the data timestamp precedes the decision timestamp.
For 13 1 capstone contract options surface and discrete hedging, test a zero-exposure case and record the expected limiting value.
For 13 1 capstone contract options surface and discrete hedging, test a negative or invalid input and require an explicit failure.
For 13 1 capstone contract options surface and discrete hedging, inspect whether rounding changes the sign of the final quantity.
For 13 1 capstone contract options surface and discrete hedging, preserve the unrounded intermediate value in the notebook output.
For 13 1 capstone contract options surface and discrete hedging, compare the implementation with a second independently written calculation.
For 13 1 capstone contract options surface and discrete hedging, report the tolerance before comparing floating-point values.
For 13 1 capstone contract options surface and discrete hedging, record the random seed only when a random draw is actually used.
For 13 1 capstone contract options surface and discrete hedging, document the sample frequency and timezone in the experiment metadata.
For 13 1 capstone contract options surface and discrete hedging, distinguish a model assumption from a fact observed in data.
For 13 1 capstone contract options surface and discrete hedging, explain which failure mode would make the formula economically misleading.
For 13 1 capstone contract options surface and discrete hedging, add a sensitivity row for a small positive perturbation.
For 13 1 capstone contract options surface and discrete hedging, add a sensitivity row for a small negative perturbation.
For 13 1 capstone contract options surface and discrete hedging, verify that units remain consistent after annualization or rescaling.
For 13 1 capstone contract options surface and discrete hedging, state whether dependence between observations changes the uncertainty calculation.
For 13 1 capstone contract options surface and discrete hedging, identify a possible look-ahead path and the timestamp check that blocks it.
For 13 1 capstone contract options surface and discrete hedging, identify a possible survivorship path and the universe check that blocks it.
For 13 1 capstone contract options surface and discrete hedging, state what synthetic data can test and what it cannot establish.
For 13 1 capstone contract options surface and discrete hedging, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 13 1 capstone contract options surface and discrete hedging, write one unit test for a known analytical value.
For 13 1 capstone contract options surface and discrete hedging, write one invariant test for a boundary or conservation relationship.
For 13 1 capstone contract options surface and discrete hedging, write one negative test for malformed input.
For 13 1 capstone contract options surface and discrete hedging, store the configuration hash beside the output artifact.
For 13 1 capstone contract options surface and discrete hedging, reproduce the calculation from a clean checkout before interpreting it.
For 13 1 capstone contract options surface and discrete hedging, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 13.1 Capstone contract: options surface and discrete hedging

1. For 13 1 capstone contract options surface and discrete hedging, define the target before looking at any computed output.
2. For 13 1 capstone contract options surface and discrete hedging, write the input vector and preserve its ordering.
3. For 13 1 capstone contract options surface and discrete hedging, record whether each quantity is a level, return, rate, price, or probability.
4. For 13 1 capstone contract options surface and discrete hedging, state the time unit and the endpoint convention.
5. For 13 1 capstone contract options surface and discrete hedging, separate deterministic arithmetic from random sampling.
6. For 13 1 capstone contract options surface and discrete hedging, use a reference value that can be computed by hand.
7. For 13 1 capstone contract options surface and discrete hedging, calculate the numerator before calculating the denominator.
8. For 13 1 capstone contract options surface and discrete hedging, check the denominator is finite and non-zero.
9. For 13 1 capstone contract options surface and discrete hedging, retain sufficient precision for the final comparison.
