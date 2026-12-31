# 9.8 Sequence Models and Honest Baselines

## Intuition

A sequence model must be compared with a baseline that uses exactly the information available at prediction time. A sophisticated architecture is not evidence of a better forecast.

## Constant baseline derivation

For observations $y=(1,2,4)$, the training mean is

$$
\bar y=\frac{1+2+4}{3}=\frac73.
$$

The constant forecast is $\hat y_i=7/3$ for every training observation. Its mean squared error is

$$
MSE=\frac13\left[
\left(1-\frac73\right)^2+
\left(2-\frac73\right)^2+
\left(4-\frac73\right)^2
\right].
$$

The squared deviations are $16/9$, $1/9$, and $25/9$. Thus

$$
MSE=\frac13\frac{16+1+25}{9}
=\frac{42}{27}=\frac{14}{9}
\approx1.5555556.
$$

## Sequence models

A lag-one linear model uses
$y_t=\alpha+\phi y_{t-1}+\varepsilon_t.$
An RNN or temporal convolution can represent richer dependencies, but the model still requires a time-ordered split, a declared forecast horizon, and an evaluation metric defined before fitting. Shuffling overlapping windows can leak the same underlying event into train and test.

## Honest comparison

Report the baseline, model, forecast horizon, loss, number of effective observations, and confidence interval. If the model does not beat the baseline after costs or stability checks, the added complexity is not justified.

## Python parity check

~~~python
import numpy as np

y = np.array([1.0, 2.0, 4.0])
baseline = np.full(y.size, y.mean())
np.testing.assert_allclose(np.mean((y - baseline) ** 2), 14 / 9)
~~~

## Competence check

Construct the one-step-ahead mean baseline using only the first two values and explain why using the full vector would be look-ahead for the third forecast.

## Beginner bridge for 9.8 Sequence Models and Honest Baselines

The lesson on 9 8 sequence models and honest baselines asks which observable or state variable is being measured.
For 9 8 sequence models and honest baselines, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 8 sequence models and honest baselines should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 8 sequence models and honest baselines] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 8 sequence models and honest baselines, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 8 sequence models and honest baselines connected to the research question.

### Numerical bridge

For 9 8 sequence models and honest baselines, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 9 8 sequence models and honest baselines is one unit, while the relative change is $1/5=0.2000$.
For 9 8 sequence models and honest baselines, this distinction matters whenever scale or units affect interpretation.

For 9 8 sequence models and honest baselines, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For 9 8 sequence models and honest baselines, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 8 sequence models and honest baselines is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 8 sequence models and honest baselines, record the sampling frequency and timezone before calculating.
For 9 8 sequence models and honest baselines, record whether observations are synthetic, historical, or live.
For 9 8 sequence models and honest baselines, state whether parameters are known, estimated, or calibrated.
For 9 8 sequence models and honest baselines, state which data were available at the decision timestamp.
For 9 8 sequence models and honest baselines, declare the currency, unit scale, and annualization convention.
For 9 8 sequence models and honest baselines, distinguish a conditional model statement from an empirical claim.
For 9 8 sequence models and honest baselines, write the boundary case that should be true at zero exposure.
For 9 8 sequence models and honest baselines, write the perturbation whose direction has a known interpretation.
For 9 8 sequence models and honest baselines, store the configuration and random seed when randomness is used.
For 9 8 sequence models and honest baselines, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 8 sequence models and honest baselines | Failure signal | 9 8 sequence models and honest baselines |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 8 sequence models and honest baselines |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 8 sequence models and honest baselines |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 8 sequence models and honest baselines |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 8 sequence models and honest baselines |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 8 sequence models and honest baselines |

### Implementation bridge

For 9 8 sequence models and honest baselines, connect the equation to the matching function under `src/quantxyz/`.
For 9 8 sequence models and honest baselines, test one analytical value and one invalid input. For 9 8 sequence models and honest baselines, compare
the library output with an independently written reference, not a copied expression.
For 9 8 sequence models and honest baselines, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 8 sequence models and honest baselines, a plausible result can still fail because the sample was revised after
the decision time. For 9 8 sequence models and honest baselines, dependence can invalidate an independent-error
formula. For 9 8 sequence models and honest baselines, omitted fees or constraints can reverse an economic conclusion.
For 9 8 sequence models and honest baselines, a calibrated parameter can fit the sample while failing out of sample.
For 9 8 sequence models and honest baselines, synthetic data can verify a code path but cannot prove a market edge.
For 9 8 sequence models and honest baselines, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 8 sequence models and honest baselines, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 8 sequence models and honest baselines, recompute the example after increasing the reference input by 10%.
For 9 8 sequence models and honest baselines, explain whether the absolute and relative conclusions agree. For
9 8 sequence models and honest baselines, add a test for the zero-input boundary and one test for a non-finite value.
For 9 8 sequence models and honest baselines, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.8 Sequence Models and Honest Baselines

For 9 8 sequence models and honest baselines, calculate the output with the reference input and write the unit beside the result.
For 9 8 sequence models and honest baselines, repeat the calculation after increasing the first input by one percent.
For 9 8 sequence models and honest baselines, compare the absolute response with the response measured in relative units.
For 9 8 sequence models and honest baselines, identify the parameter that controls scale and the parameter that controls direction.
For 9 8 sequence models and honest baselines, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 8 sequence models and honest baselines, verify that the data timestamp precedes the decision timestamp.
For 9 8 sequence models and honest baselines, test a zero-exposure case and record the expected limiting value.
For 9 8 sequence models and honest baselines, test a negative or invalid input and require an explicit failure.
For 9 8 sequence models and honest baselines, inspect whether rounding changes the sign of the final quantity.
For 9 8 sequence models and honest baselines, preserve the unrounded intermediate value in the notebook output.
For 9 8 sequence models and honest baselines, compare the implementation with a second independently written calculation.
For 9 8 sequence models and honest baselines, report the tolerance before comparing floating-point values.
For 9 8 sequence models and honest baselines, record the random seed only when a random draw is actually used.
For 9 8 sequence models and honest baselines, document the sample frequency and timezone in the experiment metadata.
For 9 8 sequence models and honest baselines, distinguish a model assumption from a fact observed in data.
For 9 8 sequence models and honest baselines, explain which failure mode would make the formula economically misleading.
For 9 8 sequence models and honest baselines, add a sensitivity row for a small positive perturbation.
For 9 8 sequence models and honest baselines, add a sensitivity row for a small negative perturbation.
For 9 8 sequence models and honest baselines, verify that units remain consistent after annualization or rescaling.
For 9 8 sequence models and honest baselines, state whether dependence between observations changes the uncertainty calculation.
For 9 8 sequence models and honest baselines, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 8 sequence models and honest baselines, identify a possible survivorship path and the universe check that blocks it.
For 9 8 sequence models and honest baselines, state what synthetic data can test and what it cannot establish.
For 9 8 sequence models and honest baselines, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 8 sequence models and honest baselines, write one unit test for a known analytical value.
For 9 8 sequence models and honest baselines, write one invariant test for a boundary or conservation relationship.
For 9 8 sequence models and honest baselines, write one negative test for malformed input.
For 9 8 sequence models and honest baselines, store the configuration hash beside the output artifact.
For 9 8 sequence models and honest baselines, reproduce the calculation from a clean checkout before interpreting it.
For 9 8 sequence models and honest baselines, finish by stating the evidence threshold required for a stronger claim.
