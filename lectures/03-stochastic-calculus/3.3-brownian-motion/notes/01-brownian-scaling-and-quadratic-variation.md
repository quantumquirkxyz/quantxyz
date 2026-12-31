# 3.3 Brownian scaling and quadratic variation

## 1. Intuition and purpose

Brownian motion is the continuous-time limit of many small independent shocks.
Its paths are continuous but almost surely nowhere differentiable. In finance,
that roughness produces the quadratic-variation term in Itô's lemma.

## 2. Prerequisites and diagram

Assume normal distributions and variance addition.

```mermaid
flowchart TD
    A[Independent increments] --> B[Variance proportional to elapsed time]
    B --> C[Brownian motion]
    C --> D[Quadratic variation]
```

## 3. Formal definition

$W_0=0$, increments are independent, and
$W_t-W_s\sim N(0,t-s)$ for $0\leq s<t$. For a uniform partition with
$\Delta t=T/n$, quadratic variation is the limit of
$\sum_{i=1}^n(W_{t_i}-W_{t_{i-1}})^2$.

## 4. Derivation

Each increment has second moment $\mathbb E[(\Delta W_i)^2]=\Delta t$.
Therefore the expected sum is

$$

\mathbb E\left[\sum_{i=1}^n(\Delta W_i)^2\right]
=\sum_{i=1}^n\Delta t=n\frac{T}{n}=T.

$$

As the mesh tends to zero, the random sum converges in probability to $T$.
This is written $[W]_T=T$.

## 5. Worked numbers

For $T=2$ and $n=4$, $\Delta t=0.5$. Each increment has variance $0.5$ and
the expected quadratic-variation sum is $4(0.5)=2$.

## 6. Pitfalls

The path variance is $t$, not $\sqrt{t}$. The standard deviation is $\sqrt{t}$.
Quadratic variation is not the same as ordinary variation.

## 7. Code bridge

`quantxyz.stochastic.brownian_motion` generates grid-point paths with the exact
finite-dimensional distribution. The next bridge is Itô integration.

## Beginner bridge for 3.3 Brownian scaling and quadratic variation

The lesson on 3 3 brownian scaling and quadratic variation asks which observable or state variable is being measured.
For 3 3 brownian scaling and quadratic variation, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 3 3 brownian scaling and quadratic variation should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 3 3 brownian scaling and quadratic variation] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 3 3 brownian scaling and quadratic variation, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 3 3 brownian scaling and quadratic variation connected to the research question.

### Numerical bridge

For 3 3 brownian scaling and quadratic variation, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 3 3 brownian scaling and quadratic variation is one unit, while the relative change is $1/4=0.2500$.
For 3 3 brownian scaling and quadratic variation, this distinction matters whenever scale or units affect interpretation.

For 3 3 brownian scaling and quadratic variation, the hand calculation is

$$

\Delta x=(5)-4=1.

$$

For 3 3 brownian scaling and quadratic variation, the limiting case is obtained by setting the perturbation to zero.
The expected output for 3 3 brownian scaling and quadratic variation is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 3 3 brownian scaling and quadratic variation, record the sampling frequency and timezone before calculating.
For 3 3 brownian scaling and quadratic variation, record whether observations are synthetic, historical, or live.
For 3 3 brownian scaling and quadratic variation, state whether parameters are known, estimated, or calibrated.
For 3 3 brownian scaling and quadratic variation, state which data were available at the decision timestamp.
For 3 3 brownian scaling and quadratic variation, declare the currency, unit scale, and annualization convention.
For 3 3 brownian scaling and quadratic variation, distinguish a conditional model statement from an empirical claim.
For 3 3 brownian scaling and quadratic variation, write the boundary case that should be true at zero exposure.
For 3 3 brownian scaling and quadratic variation, write the perturbation whose direction has a known interpretation.
For 3 3 brownian scaling and quadratic variation, store the configuration and random seed when randomness is used.
For 3 3 brownian scaling and quadratic variation, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 3 3 brownian scaling and quadratic variation | Failure signal | 3 3 brownian scaling and quadratic variation |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 3 3 brownian scaling and quadratic variation |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 3 3 brownian scaling and quadratic variation |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 3 3 brownian scaling and quadratic variation |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 3 3 brownian scaling and quadratic variation |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 3 3 brownian scaling and quadratic variation |

### Implementation bridge

For 3 3 brownian scaling and quadratic variation, connect the equation to the matching function under `src/quantxyz/`.
For 3 3 brownian scaling and quadratic variation, test one analytical value and one invalid input. For 3 3 brownian scaling and quadratic variation, compare
the library output with an independently written reference, not a copied expression.
For 3 3 brownian scaling and quadratic variation, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 3 3 brownian scaling and quadratic variation, a plausible result can still fail because the sample was revised after
the decision time. For 3 3 brownian scaling and quadratic variation, dependence can invalidate an independent-error
formula. For 3 3 brownian scaling and quadratic variation, omitted fees or constraints can reverse an economic conclusion.
For 3 3 brownian scaling and quadratic variation, a calibrated parameter can fit the sample while failing out of sample.
For 3 3 brownian scaling and quadratic variation, synthetic data can verify a code path but cannot prove a market edge.
For 3 3 brownian scaling and quadratic variation, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 3 3 brownian scaling and quadratic variation, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 3 3 brownian scaling and quadratic variation, recompute the example after increasing the reference input by 10%.
For 3 3 brownian scaling and quadratic variation, explain whether the absolute and relative conclusions agree. For
3 3 brownian scaling and quadratic variation, add a test for the zero-input boundary and one test for a non-finite value.
For 3 3 brownian scaling and quadratic variation, finish with one sentence describing what this note does not prove.

## Additional worked checks for 3.3 Brownian scaling and quadratic variation

For 3 3 brownian scaling and quadratic variation, calculate the output with the reference input and write the unit beside the result.
For 3 3 brownian scaling and quadratic variation, repeat the calculation after increasing the first input by one percent.
For 3 3 brownian scaling and quadratic variation, compare the absolute response with the response measured in relative units.
For 3 3 brownian scaling and quadratic variation, identify the parameter that controls scale and the parameter that controls direction.
For 3 3 brownian scaling and quadratic variation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 3 3 brownian scaling and quadratic variation, verify that the data timestamp precedes the decision timestamp.
For 3 3 brownian scaling and quadratic variation, test a zero-exposure case and record the expected limiting value.
For 3 3 brownian scaling and quadratic variation, test a negative or invalid input and require an explicit failure.
For 3 3 brownian scaling and quadratic variation, inspect whether rounding changes the sign of the final quantity.
For 3 3 brownian scaling and quadratic variation, preserve the unrounded intermediate value in the notebook output.
For 3 3 brownian scaling and quadratic variation, compare the implementation with a second independently written calculation.
For 3 3 brownian scaling and quadratic variation, report the tolerance before comparing floating-point values.
For 3 3 brownian scaling and quadratic variation, record the random seed only when a random draw is actually used.
For 3 3 brownian scaling and quadratic variation, document the sample frequency and timezone in the experiment metadata.
For 3 3 brownian scaling and quadratic variation, distinguish a model assumption from a fact observed in data.
For 3 3 brownian scaling and quadratic variation, explain which failure mode would make the formula economically misleading.
For 3 3 brownian scaling and quadratic variation, add a sensitivity row for a small positive perturbation.
For 3 3 brownian scaling and quadratic variation, add a sensitivity row for a small negative perturbation.
For 3 3 brownian scaling and quadratic variation, verify that units remain consistent after annualization or rescaling.
For 3 3 brownian scaling and quadratic variation, state whether dependence between observations changes the uncertainty calculation.
For 3 3 brownian scaling and quadratic variation, identify a possible look-ahead path and the timestamp check that blocks it.
For 3 3 brownian scaling and quadratic variation, identify a possible survivorship path and the universe check that blocks it.
For 3 3 brownian scaling and quadratic variation, state what synthetic data can test and what it cannot establish.
For 3 3 brownian scaling and quadratic variation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 3 3 brownian scaling and quadratic variation, write one unit test for a known analytical value.
For 3 3 brownian scaling and quadratic variation, write one invariant test for a boundary or conservation relationship.
For 3 3 brownian scaling and quadratic variation, write one negative test for malformed input.
For 3 3 brownian scaling and quadratic variation, store the configuration hash beside the output artifact.
For 3 3 brownian scaling and quadratic variation, reproduce the calculation from a clean checkout before interpreting it.
For 3 3 brownian scaling and quadratic variation, finish by stating the evidence threshold required for a stronger claim.
