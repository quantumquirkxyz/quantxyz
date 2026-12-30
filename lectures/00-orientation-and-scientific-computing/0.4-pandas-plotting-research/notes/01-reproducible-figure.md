# 0.4 Reproducible data frame and figure

## Intuition

A research figure is an output of a declared transformation, not an image
manually copied from a chart. The input schema, sort order, missing-value rule,
seed, and plotting code must be recoverable.

## Definition and calculation

For observations $x_1,\ldots,x_n$, the arithmetic mean is

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i.$$

For $x=(2,4,6)$, the numerator is $2+4+6=12$, the count is $n=3$, and
$\bar{x}=12/3=4$.

Suppose the same table contains three daily returns $0.01$, $-0.02$, and
$0.03$. The mean return is

$$
\bar{r}=\frac{0.01+(-0.02)+0.03}{3}=\frac{0.02}{3}=0.0066666667.
$$

If the rows arrive out of order, a cumulative-wealth chart can be wrong even
when the individual values are correct. Sort by the declared timestamp before
computing the cumulative product:

$$
W_t=W_0\prod_{i=1}^{t}(1+r_i).
$$

For $W_0=100$, the three ordered observations produce

$$
W_3=100(1.01)(0.98)(1.03)=101.9606.
$$

The figure must therefore state the order, the initial wealth, and whether
returns include fees or distributions.

## Python parity check

```python
import pandas as pd

frame = pd.DataFrame({"return": [0.01, -0.02, 0.03]})
assert frame["return"].mean() == (0.01 - 0.02 + 0.03) / 3
```

## Limitations

An attractive plot cannot establish causality. Always report the sampling
window, transformation, missing-value policy, units, and uncertainty alongside
the visualization. A deterministic seed makes random sampling repeatable, but
it does not make a biased sample representative.

## Beginner bridge for 0.4 Reproducible data frame and figure

The lesson on 0 4 reproducible data frame and figure asks which observable or state variable is being measured.
For 0 4 reproducible data frame and figure, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 0 4 reproducible data frame and figure should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 0 4 reproducible data frame and figure] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 0 4 reproducible data frame and figure, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 0 4 reproducible data frame and figure connected to the research question.

### Numerical bridge

For 0 4 reproducible data frame and figure, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 0 4 reproducible data frame and figure is one unit, while the relative change is $1/9=0.1111$.
For 0 4 reproducible data frame and figure, this distinction matters whenever scale or units affect interpretation.

For 0 4 reproducible data frame and figure, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 0 4 reproducible data frame and figure, the limiting case is obtained by setting the perturbation to zero.
The expected output for 0 4 reproducible data frame and figure is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 0 4 reproducible data frame and figure, record the sampling frequency and timezone before calculating.
For 0 4 reproducible data frame and figure, record whether observations are synthetic, historical, or live.
For 0 4 reproducible data frame and figure, state whether parameters are known, estimated, or calibrated.
For 0 4 reproducible data frame and figure, state which data were available at the decision timestamp.
For 0 4 reproducible data frame and figure, declare the currency, unit scale, and annualization convention.
For 0 4 reproducible data frame and figure, distinguish a conditional model statement from an empirical claim.
For 0 4 reproducible data frame and figure, write the boundary case that should be true at zero exposure.
For 0 4 reproducible data frame and figure, write the perturbation whose direction has a known interpretation.
For 0 4 reproducible data frame and figure, store the configuration and random seed when randomness is used.
For 0 4 reproducible data frame and figure, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 0 4 reproducible data frame and figure | Failure signal | 0 4 reproducible data frame and figure |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 0 4 reproducible data frame and figure |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 0 4 reproducible data frame and figure |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 0 4 reproducible data frame and figure |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 0 4 reproducible data frame and figure |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 0 4 reproducible data frame and figure |

### Implementation bridge

For 0 4 reproducible data frame and figure, connect the equation to the matching function under `src/quantxyz/`.
For 0 4 reproducible data frame and figure, test one analytical value and one invalid input. For 0 4 reproducible data frame and figure, compare
the library output with an independently written reference, not a copied expression.
For 0 4 reproducible data frame and figure, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 0 4 reproducible data frame and figure, a plausible result can still fail because the sample was revised after
the decision time. For 0 4 reproducible data frame and figure, dependence can invalidate an independent-error
formula. For 0 4 reproducible data frame and figure, omitted fees or constraints can reverse an economic conclusion.
For 0 4 reproducible data frame and figure, a calibrated parameter can fit the sample while failing out of sample.
For 0 4 reproducible data frame and figure, synthetic data can verify a code path but cannot prove a market edge.
For 0 4 reproducible data frame and figure, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 0 4 reproducible data frame and figure, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 0 4 reproducible data frame and figure, recompute the example after increasing the reference input by 10%.
For 0 4 reproducible data frame and figure, explain whether the absolute and relative conclusions agree. For
0 4 reproducible data frame and figure, add a test for the zero-input boundary and one test for a non-finite value.
For 0 4 reproducible data frame and figure, finish with one sentence describing what this note does not prove.

## Additional worked checks for 0.4 Reproducible data frame and figure

For 0 4 reproducible data frame and figure, calculate the output with the reference input and write the unit beside the result.
For 0 4 reproducible data frame and figure, repeat the calculation after increasing the first input by one percent.
For 0 4 reproducible data frame and figure, compare the absolute response with the response measured in relative units.
For 0 4 reproducible data frame and figure, identify the parameter that controls scale and the parameter that controls direction.
For 0 4 reproducible data frame and figure, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 0 4 reproducible data frame and figure, verify that the data timestamp precedes the decision timestamp.
For 0 4 reproducible data frame and figure, test a zero-exposure case and record the expected limiting value.
For 0 4 reproducible data frame and figure, test a negative or invalid input and require an explicit failure.
For 0 4 reproducible data frame and figure, inspect whether rounding changes the sign of the final quantity.
For 0 4 reproducible data frame and figure, preserve the unrounded intermediate value in the notebook output.
For 0 4 reproducible data frame and figure, compare the implementation with a second independently written calculation.
For 0 4 reproducible data frame and figure, report the tolerance before comparing floating-point values.
For 0 4 reproducible data frame and figure, record the random seed only when a random draw is actually used.
For 0 4 reproducible data frame and figure, document the sample frequency and timezone in the experiment metadata.
For 0 4 reproducible data frame and figure, distinguish a model assumption from a fact observed in data.
For 0 4 reproducible data frame and figure, explain which failure mode would make the formula economically misleading.
For 0 4 reproducible data frame and figure, add a sensitivity row for a small positive perturbation.
For 0 4 reproducible data frame and figure, add a sensitivity row for a small negative perturbation.
For 0 4 reproducible data frame and figure, verify that units remain consistent after annualization or rescaling.
For 0 4 reproducible data frame and figure, state whether dependence between observations changes the uncertainty calculation.
For 0 4 reproducible data frame and figure, identify a possible look-ahead path and the timestamp check that blocks it.
For 0 4 reproducible data frame and figure, identify a possible survivorship path and the universe check that blocks it.
For 0 4 reproducible data frame and figure, state what synthetic data can test and what it cannot establish.
For 0 4 reproducible data frame and figure, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 0 4 reproducible data frame and figure, write one unit test for a known analytical value.
For 0 4 reproducible data frame and figure, write one invariant test for a boundary or conservation relationship.
For 0 4 reproducible data frame and figure, write one negative test for malformed input.
For 0 4 reproducible data frame and figure, store the configuration hash beside the output artifact.
For 0 4 reproducible data frame and figure, reproduce the calculation from a clean checkout before interpreting it.
For 0 4 reproducible data frame and figure, finish by stating the evidence threshold required for a stronger claim.
