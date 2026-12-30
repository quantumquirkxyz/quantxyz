# 4.7 Antithetic variates

## 1. Intuition and purpose

Antithetic sampling uses negatively related shocks to reduce estimator variance.
It can improve precision for monotone payoffs, but it is not guaranteed to help
for every payoff or nonlinear transformation.

## 2. Prerequisites and diagram

```mermaid
flowchart LR
    A[Z] --> C[Payoff g(Z)]
    B[-Z] --> D[Payoff g(-Z)]
    C --> E[Pair average]
    D --> E
```

## 3. Estimator and assumptions

For symmetric $Z$, both $g(Z)$ and $g(-Z)$ have the same expectation as the
original payoff. The paired estimator is

$$
\widehat\theta_{\mathrm{anti}}=\frac{1}{M}\sum_{i=1}^M
\frac{g(Z_i)+g(-Z_i)}{2}.
$$

Its variance is one quarter of the variance of $g(Z)+g(-Z)$, which is lower
when the covariance of the pair is sufficiently negative.

## 4. Covariance calculation

Let $Y^+=g(Z)$ and $Y^-=g(-Z)$. Then

$$
\operatorname{Var}\left(\frac{Y^++Y^-}{2}\right)
=\frac14\left(\operatorname{Var}(Y^+)+\operatorname{Var}(Y^-)+2\operatorname{Cov}(Y^+,Y^-)\right).
$$

Negative covariance lowers the result.

## 5. Worked numbers

For $g(z)=z$ and $Z\sim N(0,1)$, $Y^+=Z$ and $Y^-=-Z$. Their pair average is
always zero, so the estimator variance is exactly zero for this linear target.

## 6. Pitfalls

Antithetic pairing does not change the target only when the shock distribution
is symmetric and both payoffs use the same parameterization.

## 7. Code bridge

Compare `antithetic_expectation` with plain Monte Carlo using the same seed and
report variance, not just the estimate.

## Beginner bridge for 4.7 Antithetic variates

The lesson on 4 7 antithetic variates asks which observable or state variable is being measured.
For 4 7 antithetic variates, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 4 7 antithetic variates should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 4 7 antithetic variates] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 4 7 antithetic variates, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 4 7 antithetic variates connected to the research question.

### Numerical bridge

For 4 7 antithetic variates, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 4 7 antithetic variates is one unit, while the relative change is $1/4=0.2500$.
For 4 7 antithetic variates, this distinction matters whenever scale or units affect interpretation.

For 4 7 antithetic variates, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For 4 7 antithetic variates, the limiting case is obtained by setting the perturbation to zero.
The expected output for 4 7 antithetic variates is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 4 7 antithetic variates, record the sampling frequency and timezone before calculating.
For 4 7 antithetic variates, record whether observations are synthetic, historical, or live.
For 4 7 antithetic variates, state whether parameters are known, estimated, or calibrated.
For 4 7 antithetic variates, state which data were available at the decision timestamp.
For 4 7 antithetic variates, declare the currency, unit scale, and annualization convention.
For 4 7 antithetic variates, distinguish a conditional model statement from an empirical claim.
For 4 7 antithetic variates, write the boundary case that should be true at zero exposure.
For 4 7 antithetic variates, write the perturbation whose direction has a known interpretation.
For 4 7 antithetic variates, store the configuration and random seed when randomness is used.
For 4 7 antithetic variates, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 4 7 antithetic variates | Failure signal | 4 7 antithetic variates |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 4 7 antithetic variates |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 4 7 antithetic variates |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 4 7 antithetic variates |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 4 7 antithetic variates |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 4 7 antithetic variates |

### Implementation bridge

For 4 7 antithetic variates, connect the equation to the matching function under `src/quantxyz/`.
For 4 7 antithetic variates, test one analytical value and one invalid input. For 4 7 antithetic variates, compare
the library output with an independently written reference, not a copied expression.
For 4 7 antithetic variates, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 4 7 antithetic variates, a plausible result can still fail because the sample was revised after
the decision time. For 4 7 antithetic variates, dependence can invalidate an independent-error
formula. For 4 7 antithetic variates, omitted fees or constraints can reverse an economic conclusion.
For 4 7 antithetic variates, a calibrated parameter can fit the sample while failing out of sample.
For 4 7 antithetic variates, synthetic data can verify a code path but cannot prove a market edge.
For 4 7 antithetic variates, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 4 7 antithetic variates, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 4 7 antithetic variates, recompute the example after increasing the reference input by 10%.
For 4 7 antithetic variates, explain whether the absolute and relative conclusions agree. For
4 7 antithetic variates, add a test for the zero-input boundary and one test for a non-finite value.
For 4 7 antithetic variates, finish with one sentence describing what this note does not prove.

## Additional worked checks for 4.7 Antithetic variates

For 4 7 antithetic variates, calculate the output with the reference input and write the unit beside the result.
For 4 7 antithetic variates, repeat the calculation after increasing the first input by one percent.
For 4 7 antithetic variates, compare the absolute response with the response measured in relative units.
For 4 7 antithetic variates, identify the parameter that controls scale and the parameter that controls direction.
For 4 7 antithetic variates, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 4 7 antithetic variates, verify that the data timestamp precedes the decision timestamp.
For 4 7 antithetic variates, test a zero-exposure case and record the expected limiting value.
For 4 7 antithetic variates, test a negative or invalid input and require an explicit failure.
For 4 7 antithetic variates, inspect whether rounding changes the sign of the final quantity.
For 4 7 antithetic variates, preserve the unrounded intermediate value in the notebook output.
For 4 7 antithetic variates, compare the implementation with a second independently written calculation.
For 4 7 antithetic variates, report the tolerance before comparing floating-point values.
For 4 7 antithetic variates, record the random seed only when a random draw is actually used.
For 4 7 antithetic variates, document the sample frequency and timezone in the experiment metadata.
For 4 7 antithetic variates, distinguish a model assumption from a fact observed in data.
For 4 7 antithetic variates, explain which failure mode would make the formula economically misleading.
For 4 7 antithetic variates, add a sensitivity row for a small positive perturbation.
For 4 7 antithetic variates, add a sensitivity row for a small negative perturbation.
For 4 7 antithetic variates, verify that units remain consistent after annualization or rescaling.
For 4 7 antithetic variates, state whether dependence between observations changes the uncertainty calculation.
For 4 7 antithetic variates, identify a possible look-ahead path and the timestamp check that blocks it.
For 4 7 antithetic variates, identify a possible survivorship path and the universe check that blocks it.
For 4 7 antithetic variates, state what synthetic data can test and what it cannot establish.
For 4 7 antithetic variates, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 4 7 antithetic variates, write one unit test for a known analytical value.
For 4 7 antithetic variates, write one invariant test for a boundary or conservation relationship.
For 4 7 antithetic variates, write one negative test for malformed input.
For 4 7 antithetic variates, store the configuration hash beside the output artifact.
For 4 7 antithetic variates, reproduce the calculation from a clean checkout before interpreting it.
For 4 7 antithetic variates, finish by stating the evidence threshold required for a stronger claim.
