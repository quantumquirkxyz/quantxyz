# 4.9 Least-squares calibration

## 1. Intuition and purpose

Calibration chooses model parameters so model outputs approximate observations.
The objective is an estimation device, not proof that the model is true.

## 2. Prerequisites and diagram

```mermaid
flowchart LR
    A[Parameters] --> B[Model outputs]
    B --> C[Residuals]
    C --> D[Objective]
    D --> A
```

## 3. Objective and assumptions

For observations $y_i$ and model values $m_i(\theta)$, ordinary least squares
minimizes

$$
J(\theta)=\sum_{i=1}^n(y_i-m_i(\theta))^2.
$$

The loss treats observations as comparable and uses squared error; different
noise models require different weighting or likelihoods.

## 4. One-parameter derivation

Let $m_i(\theta)=\theta x_i$. Differentiating,

$$
J(\theta)=\sum_i(y_i-\theta x_i)^2,
$$

$$
J'(\theta)=\sum_i2(y_i-\theta x_i)(-x_i)
=-2\sum_i x_iy_i+2\theta\sum_i x_i^2.
$$

Setting $J'(\theta)=0$ gives

$$
\widehat\theta=\frac{\sum_i x_iy_i}{\sum_i x_i^2}.
$$

## 5. Worked numbers

For $(x_1,y_1)=(1,2)$ and $(x_2,y_2)=(2,5)$,

$$
\widehat\theta=\frac{1(2)+2(5)}{1^2+2^2}=\frac{12}{5}=2.4.
$$

Model values are $2.4$ and $4.8$; residuals are $-0.4$ and $0.2$, so
$J=0.16+0.04=0.20$.

## 6. Pitfalls

Low training error can result from overfitting, non-identifiability, or data
leakage. Calibration error and model misspecification are distinct.

## 7. Code bridge

Use deterministic synthetic data, document the objective, and test recovered
parameters against a known construction before using market data.

## Beginner bridge for 4.9 Least-squares calibration

The lesson on 4 9 least squares calibration asks which observable or state variable is being measured.
For 4 9 least squares calibration, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 4 9 least squares calibration should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 4 9 least squares calibration] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 4 9 least squares calibration, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 4 9 least squares calibration connected to the research question.

### Numerical bridge

For 4 9 least squares calibration, use a reference input of 8 units and a perturbed input of 9 units.
The absolute change for 4 9 least squares calibration is one unit, while the relative change is $1/8=0.1250$.
For 4 9 least squares calibration, this distinction matters whenever scale or units affect interpretation.

For 4 9 least squares calibration, the hand calculation is

$$
\Delta x=(9)-8=1.
$$

For 4 9 least squares calibration, the limiting case is obtained by setting the perturbation to zero.
The expected output for 4 9 least squares calibration is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 4 9 least squares calibration, record the sampling frequency and timezone before calculating.
For 4 9 least squares calibration, record whether observations are synthetic, historical, or live.
For 4 9 least squares calibration, state whether parameters are known, estimated, or calibrated.
For 4 9 least squares calibration, state which data were available at the decision timestamp.
For 4 9 least squares calibration, declare the currency, unit scale, and annualization convention.
For 4 9 least squares calibration, distinguish a conditional model statement from an empirical claim.
For 4 9 least squares calibration, write the boundary case that should be true at zero exposure.
For 4 9 least squares calibration, write the perturbation whose direction has a known interpretation.
For 4 9 least squares calibration, store the configuration and random seed when randomness is used.
For 4 9 least squares calibration, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 4 9 least squares calibration | Failure signal | 4 9 least squares calibration |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 4 9 least squares calibration |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 4 9 least squares calibration |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 4 9 least squares calibration |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 4 9 least squares calibration |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 4 9 least squares calibration |

### Implementation bridge

For 4 9 least squares calibration, connect the equation to the matching function under `src/quantxyz/`.
For 4 9 least squares calibration, test one analytical value and one invalid input. For 4 9 least squares calibration, compare
the library output with an independently written reference, not a copied expression.
For 4 9 least squares calibration, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 4 9 least squares calibration, a plausible result can still fail because the sample was revised after
the decision time. For 4 9 least squares calibration, dependence can invalidate an independent-error
formula. For 4 9 least squares calibration, omitted fees or constraints can reverse an economic conclusion.
For 4 9 least squares calibration, a calibrated parameter can fit the sample while failing out of sample.
For 4 9 least squares calibration, synthetic data can verify a code path but cannot prove a market edge.
For 4 9 least squares calibration, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 4 9 least squares calibration, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 4 9 least squares calibration, recompute the example after increasing the reference input by 10%.
For 4 9 least squares calibration, explain whether the absolute and relative conclusions agree. For
4 9 least squares calibration, add a test for the zero-input boundary and one test for a non-finite value.
For 4 9 least squares calibration, finish with one sentence describing what this note does not prove.

## Additional worked checks for 4.9 Least-squares calibration

For 4 9 least squares calibration, calculate the output with the reference input and write the unit beside the result.
For 4 9 least squares calibration, repeat the calculation after increasing the first input by one percent.
For 4 9 least squares calibration, compare the absolute response with the response measured in relative units.
For 4 9 least squares calibration, identify the parameter that controls scale and the parameter that controls direction.
For 4 9 least squares calibration, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 4 9 least squares calibration, verify that the data timestamp precedes the decision timestamp.
For 4 9 least squares calibration, test a zero-exposure case and record the expected limiting value.
For 4 9 least squares calibration, test a negative or invalid input and require an explicit failure.
For 4 9 least squares calibration, inspect whether rounding changes the sign of the final quantity.
For 4 9 least squares calibration, preserve the unrounded intermediate value in the notebook output.
For 4 9 least squares calibration, compare the implementation with a second independently written calculation.
For 4 9 least squares calibration, report the tolerance before comparing floating-point values.
For 4 9 least squares calibration, record the random seed only when a random draw is actually used.
For 4 9 least squares calibration, document the sample frequency and timezone in the experiment metadata.
For 4 9 least squares calibration, distinguish a model assumption from a fact observed in data.
For 4 9 least squares calibration, explain which failure mode would make the formula economically misleading.
For 4 9 least squares calibration, add a sensitivity row for a small positive perturbation.
For 4 9 least squares calibration, add a sensitivity row for a small negative perturbation.
For 4 9 least squares calibration, verify that units remain consistent after annualization or rescaling.
For 4 9 least squares calibration, state whether dependence between observations changes the uncertainty calculation.
For 4 9 least squares calibration, identify a possible look-ahead path and the timestamp check that blocks it.
For 4 9 least squares calibration, identify a possible survivorship path and the universe check that blocks it.
For 4 9 least squares calibration, state what synthetic data can test and what it cannot establish.
For 4 9 least squares calibration, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 4 9 least squares calibration, write one unit test for a known analytical value.
For 4 9 least squares calibration, write one invariant test for a boundary or conservation relationship.
For 4 9 least squares calibration, write one negative test for malformed input.
For 4 9 least squares calibration, store the configuration hash beside the output artifact.
For 4 9 least squares calibration, reproduce the calculation from a clean checkout before interpreting it.
For 4 9 least squares calibration, finish by stating the evidence threshold required for a stronger claim.
