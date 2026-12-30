# 13.3 Capstone contract: leakage-safe factors and risk parity

## Intuition and definition

The pipeline must freeze a point-in-time universe, create features using only
past observations, estimate covariance on the training window, then solve the
portfolio problem. Equal risk contribution asks for $w_i(\Sigma w)_i$ to be
equal across assets.

## Complete numbers

With two uncorrelated assets and volatilities $10\%$ and $20\%$, inverse-vol
weights are proportional to $(10,5)$. Normalize: total $15$, so
$w_1=10/15=2/3$ and $w_2=5/15=1/3$. Each contribution is
$w_i^2\sigma_i^2$: $(2/3)^2(0.1)^2=0.00444444$ and
$(1/3)^2(0.2)^2=0.00444444$.

## Python parity check

```python
import numpy as np

w = np.array([2 / 3, 1 / 3])
sigma = np.array([0.10, 0.20])
assert np.allclose(w * w * sigma * sigma, [4 / 900, 4 / 900])
```

## Limitations

Estimated covariance is noisy and regime-dependent. A clean split, turnover,
capacity, multiple-testing controls, and post-publication replay are required.

## Beginner bridge for 13.3 Capstone contract: leakage-safe factors and risk parity

The lesson on 13 3 capstone contract leakage safe factors and risk parity asks which observable or state variable is being measured.
For 13 3 capstone contract leakage safe factors and risk parity, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 13 3 capstone contract leakage safe factors and risk parity should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 13 3 capstone contract leakage safe factors and risk parity] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 13 3 capstone contract leakage safe factors and risk parity, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 13 3 capstone contract leakage safe factors and risk parity connected to the research question.

### Numerical bridge

For 13 3 capstone contract leakage safe factors and risk parity, use a reference input of 6 units and a perturbed input of 7 units.
The absolute change for 13 3 capstone contract leakage safe factors and risk parity is one unit, while the relative change is $1/6=0.1667$.
For 13 3 capstone contract leakage safe factors and risk parity, this distinction matters whenever scale or units affect interpretation.

For 13 3 capstone contract leakage safe factors and risk parity, the hand calculation is

$$
\Delta x=(7)-6=1.
$$

For 13 3 capstone contract leakage safe factors and risk parity, the limiting case is obtained by setting the perturbation to zero.
The expected output for 13 3 capstone contract leakage safe factors and risk parity is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 13 3 capstone contract leakage safe factors and risk parity, record the sampling frequency and timezone before calculating.
For 13 3 capstone contract leakage safe factors and risk parity, record whether observations are synthetic, historical, or live.
For 13 3 capstone contract leakage safe factors and risk parity, state whether parameters are known, estimated, or calibrated.
For 13 3 capstone contract leakage safe factors and risk parity, state which data were available at the decision timestamp.
For 13 3 capstone contract leakage safe factors and risk parity, declare the currency, unit scale, and annualization convention.
For 13 3 capstone contract leakage safe factors and risk parity, distinguish a conditional model statement from an empirical claim.
For 13 3 capstone contract leakage safe factors and risk parity, write the boundary case that should be true at zero exposure.
For 13 3 capstone contract leakage safe factors and risk parity, write the perturbation whose direction has a known interpretation.
For 13 3 capstone contract leakage safe factors and risk parity, store the configuration and random seed when randomness is used.
For 13 3 capstone contract leakage safe factors and risk parity, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 13 3 capstone contract leakage safe factors and risk parity | Failure signal | 13 3 capstone contract leakage safe factors and risk parity |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 13 3 capstone contract leakage safe factors and risk parity |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 13 3 capstone contract leakage safe factors and risk parity |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 13 3 capstone contract leakage safe factors and risk parity |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 13 3 capstone contract leakage safe factors and risk parity |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 13 3 capstone contract leakage safe factors and risk parity |

### Implementation bridge

For 13 3 capstone contract leakage safe factors and risk parity, connect the equation to the matching function under `src/quantxyz/`.
For 13 3 capstone contract leakage safe factors and risk parity, test one analytical value and one invalid input. For 13 3 capstone contract leakage safe factors and risk parity, compare
the library output with an independently written reference, not a copied expression.
For 13 3 capstone contract leakage safe factors and risk parity, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 13 3 capstone contract leakage safe factors and risk parity, a plausible result can still fail because the sample was revised after
the decision time. For 13 3 capstone contract leakage safe factors and risk parity, dependence can invalidate an independent-error
formula. For 13 3 capstone contract leakage safe factors and risk parity, omitted fees or constraints can reverse an economic conclusion.
For 13 3 capstone contract leakage safe factors and risk parity, a calibrated parameter can fit the sample while failing out of sample.
For 13 3 capstone contract leakage safe factors and risk parity, synthetic data can verify a code path but cannot prove a market edge.
For 13 3 capstone contract leakage safe factors and risk parity, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 13 3 capstone contract leakage safe factors and risk parity, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 13 3 capstone contract leakage safe factors and risk parity, recompute the example after increasing the reference input by 10%.
For 13 3 capstone contract leakage safe factors and risk parity, explain whether the absolute and relative conclusions agree. For
13 3 capstone contract leakage safe factors and risk parity, add a test for the zero-input boundary and one test for a non-finite value.
For 13 3 capstone contract leakage safe factors and risk parity, finish with one sentence describing what this note does not prove.

## Additional worked checks for 13.3 Capstone contract: leakage-safe factors and risk parity

For 13 3 capstone contract leakage safe factors and risk parity, calculate the output with the reference input and write the unit beside the result.
For 13 3 capstone contract leakage safe factors and risk parity, repeat the calculation after increasing the first input by one percent.
For 13 3 capstone contract leakage safe factors and risk parity, compare the absolute response with the response measured in relative units.
For 13 3 capstone contract leakage safe factors and risk parity, identify the parameter that controls scale and the parameter that controls direction.
For 13 3 capstone contract leakage safe factors and risk parity, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 13 3 capstone contract leakage safe factors and risk parity, verify that the data timestamp precedes the decision timestamp.
For 13 3 capstone contract leakage safe factors and risk parity, test a zero-exposure case and record the expected limiting value.
For 13 3 capstone contract leakage safe factors and risk parity, test a negative or invalid input and require an explicit failure.
For 13 3 capstone contract leakage safe factors and risk parity, inspect whether rounding changes the sign of the final quantity.
For 13 3 capstone contract leakage safe factors and risk parity, preserve the unrounded intermediate value in the notebook output.
For 13 3 capstone contract leakage safe factors and risk parity, compare the implementation with a second independently written calculation.
For 13 3 capstone contract leakage safe factors and risk parity, report the tolerance before comparing floating-point values.
For 13 3 capstone contract leakage safe factors and risk parity, record the random seed only when a random draw is actually used.
For 13 3 capstone contract leakage safe factors and risk parity, document the sample frequency and timezone in the experiment metadata.
For 13 3 capstone contract leakage safe factors and risk parity, distinguish a model assumption from a fact observed in data.
For 13 3 capstone contract leakage safe factors and risk parity, explain which failure mode would make the formula economically misleading.
For 13 3 capstone contract leakage safe factors and risk parity, add a sensitivity row for a small positive perturbation.
For 13 3 capstone contract leakage safe factors and risk parity, add a sensitivity row for a small negative perturbation.
For 13 3 capstone contract leakage safe factors and risk parity, verify that units remain consistent after annualization or rescaling.
For 13 3 capstone contract leakage safe factors and risk parity, state whether dependence between observations changes the uncertainty calculation.
For 13 3 capstone contract leakage safe factors and risk parity, identify a possible look-ahead path and the timestamp check that blocks it.
For 13 3 capstone contract leakage safe factors and risk parity, identify a possible survivorship path and the universe check that blocks it.
For 13 3 capstone contract leakage safe factors and risk parity, state what synthetic data can test and what it cannot establish.
For 13 3 capstone contract leakage safe factors and risk parity, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 13 3 capstone contract leakage safe factors and risk parity, write one unit test for a known analytical value.
For 13 3 capstone contract leakage safe factors and risk parity, write one invariant test for a boundary or conservation relationship.
For 13 3 capstone contract leakage safe factors and risk parity, write one negative test for malformed input.
For 13 3 capstone contract leakage safe factors and risk parity, store the configuration hash beside the output artifact.
For 13 3 capstone contract leakage safe factors and risk parity, reproduce the calculation from a clean checkout before interpreting it.
For 13 3 capstone contract leakage safe factors and risk parity, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 13.3 Capstone contract: leakage-safe factors and risk parity

1. For 13 3 capstone contract leakage safe factors and risk parity, define the target before looking at any computed output.
2. For 13 3 capstone contract leakage safe factors and risk parity, write the input vector and preserve its ordering.
3. For 13 3 capstone contract leakage safe factors and risk parity, record whether each quantity is a level, return, rate, price, or probability.
4. For 13 3 capstone contract leakage safe factors and risk parity, state the time unit and the endpoint convention.
5. For 13 3 capstone contract leakage safe factors and risk parity, separate deterministic arithmetic from random sampling.
6. For 13 3 capstone contract leakage safe factors and risk parity, use a reference value that can be computed by hand.
7. For 13 3 capstone contract leakage safe factors and risk parity, calculate the numerator before calculating the denominator.
