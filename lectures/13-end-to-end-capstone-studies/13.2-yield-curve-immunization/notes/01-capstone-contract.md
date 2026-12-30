# 13.2 Capstone contract: curve bootstrapping and immunization

## Intuition

Immunization chooses holdings whose value and first-order rate sensitivity
match a liability. It is a constrained replication problem, not simply “buy a
long bond.”

## Definition and complete numbers

For asset price $P_A$, duration $D_A$, and liability price $P_L$, two positions
$w_1,w_2$ satisfy value matching $w_1P_1+w_2P_2=P_L$ and duration matching
$w_1P_1D_1+w_2P_2D_2=P_LD_L$.

Let $P_1=P_2=100$, $D_1=2$, $D_2=6$, $P_L=100$, $D_L=4$. Divide both equations
by $100$: $w_1+w_2=1$ and $2w_1+6w_2=4$. Subtract twice the first equation:
$4w_2=2$, so $w_2=0.5$ and $w_1=0.5$.

## Python parity check

```python
import numpy as np

solution = np.linalg.solve([[100, 100], [200, 600]], [100, 400])
assert np.allclose(solution, [0.5, 0.5])
```

## Limitations

Duration matching does not immunize against curve twists, convexity mismatch,
credit migration, or cash-flow uncertainty.

## Beginner bridge for 13.2 Capstone contract: curve bootstrapping and immunization

The lesson on 13 2 capstone contract curve bootstrapping and immunization asks which observable or state variable is being measured.
For 13 2 capstone contract curve bootstrapping and immunization, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 13 2 capstone contract curve bootstrapping and immunization should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 13 2 capstone contract curve bootstrapping and immunization] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 13 2 capstone contract curve bootstrapping and immunization, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 13 2 capstone contract curve bootstrapping and immunization connected to the research question.

### Numerical bridge

For 13 2 capstone contract curve bootstrapping and immunization, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for 13 2 capstone contract curve bootstrapping and immunization is one unit, while the relative change is $1/3=0.3333$.
For 13 2 capstone contract curve bootstrapping and immunization, this distinction matters whenever scale or units affect interpretation.

For 13 2 capstone contract curve bootstrapping and immunization, the hand calculation is

$$
\Delta x=(4)-3=1.
$$

For 13 2 capstone contract curve bootstrapping and immunization, the limiting case is obtained by setting the perturbation to zero.
The expected output for 13 2 capstone contract curve bootstrapping and immunization is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 13 2 capstone contract curve bootstrapping and immunization, record the sampling frequency and timezone before calculating.
For 13 2 capstone contract curve bootstrapping and immunization, record whether observations are synthetic, historical, or live.
For 13 2 capstone contract curve bootstrapping and immunization, state whether parameters are known, estimated, or calibrated.
For 13 2 capstone contract curve bootstrapping and immunization, state which data were available at the decision timestamp.
For 13 2 capstone contract curve bootstrapping and immunization, declare the currency, unit scale, and annualization convention.
For 13 2 capstone contract curve bootstrapping and immunization, distinguish a conditional model statement from an empirical claim.
For 13 2 capstone contract curve bootstrapping and immunization, write the boundary case that should be true at zero exposure.
For 13 2 capstone contract curve bootstrapping and immunization, write the perturbation whose direction has a known interpretation.
For 13 2 capstone contract curve bootstrapping and immunization, store the configuration and random seed when randomness is used.
For 13 2 capstone contract curve bootstrapping and immunization, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 13 2 capstone contract curve bootstrapping and immunization | Failure signal | 13 2 capstone contract curve bootstrapping and immunization |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 13 2 capstone contract curve bootstrapping and immunization |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 13 2 capstone contract curve bootstrapping and immunization |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 13 2 capstone contract curve bootstrapping and immunization |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 13 2 capstone contract curve bootstrapping and immunization |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 13 2 capstone contract curve bootstrapping and immunization |

### Implementation bridge

For 13 2 capstone contract curve bootstrapping and immunization, connect the equation to the matching function under `src/quantxyz/`.
For 13 2 capstone contract curve bootstrapping and immunization, test one analytical value and one invalid input. For 13 2 capstone contract curve bootstrapping and immunization, compare
the library output with an independently written reference, not a copied expression.
For 13 2 capstone contract curve bootstrapping and immunization, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 13 2 capstone contract curve bootstrapping and immunization, a plausible result can still fail because the sample was revised after
the decision time. For 13 2 capstone contract curve bootstrapping and immunization, dependence can invalidate an independent-error
formula. For 13 2 capstone contract curve bootstrapping and immunization, omitted fees or constraints can reverse an economic conclusion.
For 13 2 capstone contract curve bootstrapping and immunization, a calibrated parameter can fit the sample while failing out of sample.
For 13 2 capstone contract curve bootstrapping and immunization, synthetic data can verify a code path but cannot prove a market edge.
For 13 2 capstone contract curve bootstrapping and immunization, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 13 2 capstone contract curve bootstrapping and immunization, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 13 2 capstone contract curve bootstrapping and immunization, recompute the example after increasing the reference input by 10%.
For 13 2 capstone contract curve bootstrapping and immunization, explain whether the absolute and relative conclusions agree. For
13 2 capstone contract curve bootstrapping and immunization, add a test for the zero-input boundary and one test for a non-finite value.
For 13 2 capstone contract curve bootstrapping and immunization, finish with one sentence describing what this note does not prove.

## Additional worked checks for 13.2 Capstone contract: curve bootstrapping and immunization

For 13 2 capstone contract curve bootstrapping and immunization, calculate the output with the reference input and write the unit beside the result.
For 13 2 capstone contract curve bootstrapping and immunization, repeat the calculation after increasing the first input by one percent.
For 13 2 capstone contract curve bootstrapping and immunization, compare the absolute response with the response measured in relative units.
For 13 2 capstone contract curve bootstrapping and immunization, identify the parameter that controls scale and the parameter that controls direction.
For 13 2 capstone contract curve bootstrapping and immunization, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 13 2 capstone contract curve bootstrapping and immunization, verify that the data timestamp precedes the decision timestamp.
For 13 2 capstone contract curve bootstrapping and immunization, test a zero-exposure case and record the expected limiting value.
For 13 2 capstone contract curve bootstrapping and immunization, test a negative or invalid input and require an explicit failure.
For 13 2 capstone contract curve bootstrapping and immunization, inspect whether rounding changes the sign of the final quantity.
For 13 2 capstone contract curve bootstrapping and immunization, preserve the unrounded intermediate value in the notebook output.
For 13 2 capstone contract curve bootstrapping and immunization, compare the implementation with a second independently written calculation.
For 13 2 capstone contract curve bootstrapping and immunization, report the tolerance before comparing floating-point values.
For 13 2 capstone contract curve bootstrapping and immunization, record the random seed only when a random draw is actually used.
For 13 2 capstone contract curve bootstrapping and immunization, document the sample frequency and timezone in the experiment metadata.
For 13 2 capstone contract curve bootstrapping and immunization, distinguish a model assumption from a fact observed in data.
For 13 2 capstone contract curve bootstrapping and immunization, explain which failure mode would make the formula economically misleading.
For 13 2 capstone contract curve bootstrapping and immunization, add a sensitivity row for a small positive perturbation.
For 13 2 capstone contract curve bootstrapping and immunization, add a sensitivity row for a small negative perturbation.
For 13 2 capstone contract curve bootstrapping and immunization, verify that units remain consistent after annualization or rescaling.
For 13 2 capstone contract curve bootstrapping and immunization, state whether dependence between observations changes the uncertainty calculation.
For 13 2 capstone contract curve bootstrapping and immunization, identify a possible look-ahead path and the timestamp check that blocks it.
For 13 2 capstone contract curve bootstrapping and immunization, identify a possible survivorship path and the universe check that blocks it.
For 13 2 capstone contract curve bootstrapping and immunization, state what synthetic data can test and what it cannot establish.
For 13 2 capstone contract curve bootstrapping and immunization, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 13 2 capstone contract curve bootstrapping and immunization, write one unit test for a known analytical value.
For 13 2 capstone contract curve bootstrapping and immunization, write one invariant test for a boundary or conservation relationship.
For 13 2 capstone contract curve bootstrapping and immunization, write one negative test for malformed input.
For 13 2 capstone contract curve bootstrapping and immunization, store the configuration hash beside the output artifact.
For 13 2 capstone contract curve bootstrapping and immunization, reproduce the calculation from a clean checkout before interpreting it.
For 13 2 capstone contract curve bootstrapping and immunization, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 13.2 Capstone contract: curve bootstrapping and immunization

1. For 13 2 capstone contract curve bootstrapping and immunization, define the target before looking at any computed output.
2. For 13 2 capstone contract curve bootstrapping and immunization, write the input vector and preserve its ordering.
3. For 13 2 capstone contract curve bootstrapping and immunization, record whether each quantity is a level, return, rate, price, or probability.
4. For 13 2 capstone contract curve bootstrapping and immunization, state the time unit and the endpoint convention.
5. For 13 2 capstone contract curve bootstrapping and immunization, separate deterministic arithmetic from random sampling.
6. For 13 2 capstone contract curve bootstrapping and immunization, use a reference value that can be computed by hand.
7. For 13 2 capstone contract curve bootstrapping and immunization, calculate the numerator before calculating the denominator.
8. For 13 2 capstone contract curve bootstrapping and immunization, check the denominator is finite and non-zero.
