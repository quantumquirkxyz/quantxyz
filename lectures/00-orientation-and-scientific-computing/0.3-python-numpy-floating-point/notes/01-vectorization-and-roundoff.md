# 0.3 Vectorization and floating-point accuracy

## Intuition and definition

Vectorization applies one mathematical operation to an array rather than
writing a separate loop for every observation. Floating-point numbers are
finite binary approximations, so subtraction of nearly equal numbers can lose
significant digits.

For returns $R_t=P_t/P_{t-1}-1$, a vectorized array computes every $R_t$ from
the same formula. The log-return identity is $r_t=\log(P_t)-\log(P_{t-1})$.

## Derivation and complete numbers

Take prices $(100, 101, 100.50)$. First return:

$$R_1=101/100-1=0.01.$$

Second return:

$$R_2=100.50/101-1=-0.00495049505.$$

The wealth check is $100(1+R_1)(1+R_2)=100.50$, while the sum of simple
returns is $0.00504950495$ and is not the compounded result.

## Python parity check

```python
import numpy as np

prices = np.array([100.0, 101.0, 100.5])
returns = prices[1:] / prices[:-1] - 1.0
assert np.allclose(100.0 * np.prod(1.0 + returns), 100.5)
assert np.allclose(returns, [0.01, -0.00495049505])
```

## Limitations

Vectorization improves clarity and speed but does not repair bad timestamps,
missing prices, or look-ahead leakage.

## Beginner bridge for 0.3 Vectorization and floating-point accuracy

The lesson on 0 3 vectorization and floating point accuracy asks which observable or state variable is being measured.
For 0 3 vectorization and floating point accuracy, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 0 3 vectorization and floating point accuracy should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 0 3 vectorization and floating point accuracy] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 0 3 vectorization and floating point accuracy, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 0 3 vectorization and floating point accuracy connected to the research question.

### Numerical bridge

For 0 3 vectorization and floating point accuracy, use a reference input of 8 units and a perturbed input of 9 units.
The absolute change for 0 3 vectorization and floating point accuracy is one unit, while the relative change is $1/8=0.1250$.
For 0 3 vectorization and floating point accuracy, this distinction matters whenever scale or units affect interpretation.

For 0 3 vectorization and floating point accuracy, the hand calculation is

$$
\Delta x=(9)-8=1.
$$

For 0 3 vectorization and floating point accuracy, the limiting case is obtained by setting the perturbation to zero.
The expected output for 0 3 vectorization and floating point accuracy is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 0 3 vectorization and floating point accuracy, record the sampling frequency and timezone before calculating.
For 0 3 vectorization and floating point accuracy, record whether observations are synthetic, historical, or live.
For 0 3 vectorization and floating point accuracy, state whether parameters are known, estimated, or calibrated.
For 0 3 vectorization and floating point accuracy, state which data were available at the decision timestamp.
For 0 3 vectorization and floating point accuracy, declare the currency, unit scale, and annualization convention.
For 0 3 vectorization and floating point accuracy, distinguish a conditional model statement from an empirical claim.
For 0 3 vectorization and floating point accuracy, write the boundary case that should be true at zero exposure.
For 0 3 vectorization and floating point accuracy, write the perturbation whose direction has a known interpretation.
For 0 3 vectorization and floating point accuracy, store the configuration and random seed when randomness is used.
For 0 3 vectorization and floating point accuracy, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 0 3 vectorization and floating point accuracy | Failure signal | 0 3 vectorization and floating point accuracy |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 0 3 vectorization and floating point accuracy |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 0 3 vectorization and floating point accuracy |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 0 3 vectorization and floating point accuracy |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 0 3 vectorization and floating point accuracy |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 0 3 vectorization and floating point accuracy |

### Implementation bridge

For 0 3 vectorization and floating point accuracy, connect the equation to the matching function under `src/quantxyz/`.
For 0 3 vectorization and floating point accuracy, test one analytical value and one invalid input. For 0 3 vectorization and floating point accuracy, compare
the library output with an independently written reference, not a copied expression.
For 0 3 vectorization and floating point accuracy, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 0 3 vectorization and floating point accuracy, a plausible result can still fail because the sample was revised after
the decision time. For 0 3 vectorization and floating point accuracy, dependence can invalidate an independent-error
formula. For 0 3 vectorization and floating point accuracy, omitted fees or constraints can reverse an economic conclusion.
For 0 3 vectorization and floating point accuracy, a calibrated parameter can fit the sample while failing out of sample.
For 0 3 vectorization and floating point accuracy, synthetic data can verify a code path but cannot prove a market edge.
For 0 3 vectorization and floating point accuracy, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 0 3 vectorization and floating point accuracy, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 0 3 vectorization and floating point accuracy, recompute the example after increasing the reference input by 10%.
For 0 3 vectorization and floating point accuracy, explain whether the absolute and relative conclusions agree. For
0 3 vectorization and floating point accuracy, add a test for the zero-input boundary and one test for a non-finite value.
For 0 3 vectorization and floating point accuracy, finish with one sentence describing what this note does not prove.

## Additional worked checks for 0.3 Vectorization and floating-point accuracy

For 0 3 vectorization and floating point accuracy, calculate the output with the reference input and write the unit beside the result.
For 0 3 vectorization and floating point accuracy, repeat the calculation after increasing the first input by one percent.
For 0 3 vectorization and floating point accuracy, compare the absolute response with the response measured in relative units.
For 0 3 vectorization and floating point accuracy, identify the parameter that controls scale and the parameter that controls direction.
For 0 3 vectorization and floating point accuracy, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 0 3 vectorization and floating point accuracy, verify that the data timestamp precedes the decision timestamp.
For 0 3 vectorization and floating point accuracy, test a zero-exposure case and record the expected limiting value.
For 0 3 vectorization and floating point accuracy, test a negative or invalid input and require an explicit failure.
For 0 3 vectorization and floating point accuracy, inspect whether rounding changes the sign of the final quantity.
For 0 3 vectorization and floating point accuracy, preserve the unrounded intermediate value in the notebook output.
For 0 3 vectorization and floating point accuracy, compare the implementation with a second independently written calculation.
For 0 3 vectorization and floating point accuracy, report the tolerance before comparing floating-point values.
For 0 3 vectorization and floating point accuracy, record the random seed only when a random draw is actually used.
For 0 3 vectorization and floating point accuracy, document the sample frequency and timezone in the experiment metadata.
For 0 3 vectorization and floating point accuracy, distinguish a model assumption from a fact observed in data.
For 0 3 vectorization and floating point accuracy, explain which failure mode would make the formula economically misleading.
For 0 3 vectorization and floating point accuracy, add a sensitivity row for a small positive perturbation.
For 0 3 vectorization and floating point accuracy, add a sensitivity row for a small negative perturbation.
For 0 3 vectorization and floating point accuracy, verify that units remain consistent after annualization or rescaling.
For 0 3 vectorization and floating point accuracy, state whether dependence between observations changes the uncertainty calculation.
For 0 3 vectorization and floating point accuracy, identify a possible look-ahead path and the timestamp check that blocks it.
For 0 3 vectorization and floating point accuracy, identify a possible survivorship path and the universe check that blocks it.
For 0 3 vectorization and floating point accuracy, state what synthetic data can test and what it cannot establish.
For 0 3 vectorization and floating point accuracy, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 0 3 vectorization and floating point accuracy, write one unit test for a known analytical value.
For 0 3 vectorization and floating point accuracy, write one invariant test for a boundary or conservation relationship.
For 0 3 vectorization and floating point accuracy, write one negative test for malformed input.
For 0 3 vectorization and floating point accuracy, store the configuration hash beside the output artifact.
For 0 3 vectorization and floating point accuracy, reproduce the calculation from a clean checkout before interpreting it.
For 0 3 vectorization and floating point accuracy, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 0.3 Vectorization and floating-point accuracy

1. For 0 3 vectorization and floating point accuracy, define the target before looking at any computed output.
2. For 0 3 vectorization and floating point accuracy, write the input vector and preserve its ordering.
3. For 0 3 vectorization and floating point accuracy, record whether each quantity is a level, return, rate, price, or probability.
