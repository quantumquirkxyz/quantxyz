# 3.4 Itô integrals and Itô isometry

## 1. Intuition and purpose

An Itô integral accumulates random shocks after multiplying each shock by a
coefficient known just before that shock. This “past-only” rule is the source of
adaptedness and prevents using future information in a model.

## 2. Prerequisites and diagram

Assume Brownian increments and squared-integrable random variables.

```mermaid
flowchart LR
    A[Predictable coefficient] --> C[Coefficient times Brownian increment]
    B[Independent shock] --> C
    C --> D[Itô integral]
```

## 3. Definition and assumptions

For a step process $H_t=H_i$ on $(t_i,t_{i+1}]$, define

$$

\int_0^T H_t\,dW_t=\sum_{i=0}^{n-1}H_i(W_{t_{i+1}}-W_{t_i}),

$$

where $H_i$ is measurable using information available at $t_i$ and
$\mathbb E[\int_0^T H_t^2\,dt]<\infty$.

## 4. Itô isometry derivation

For independent increments, cross terms have zero expectation. Thus

$$

\begin{aligned}
\mathbb E\left[\left(\sum_iH_i\Delta W_i\right)^2\right]
&=\sum_i\mathbb E[H_i^2(\Delta W_i)^2]\
&=\sum_i\mathbb E[H_i^2]\Delta t_i\
&=\mathbb E\left[\int_0^T H_t^2\,dt\right].
\end{aligned}

$$

## 5. Worked numbers

Let $H_t=2$ on $[0,1]$. Then the integral is $2W_1$, its mean is zero, and

$$

\mathbb E[(2W_1)^2]=4\mathrm{Var}(W_1)=4.

$$

The isometry gives the same answer: $\int_0^1 2^2\,dt=4$.

## 6. Pitfalls

Using $H_{i+1}$ instead of $H_i$ can introduce future information. The isometry
requires square integrability; it does not say the integral is deterministic.

## 7. Code bridge

Use deterministic arrays of increments to test step-process sums before moving
to continuous-time limits.

## Beginner bridge for 3.4 Itô integrals and Itô isometry

The lesson on 3 4 it integrals and it isometry asks which observable or state variable is being measured.
For 3 4 it integrals and it isometry, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 3 4 it integrals and it isometry should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 3 4 it integrals and it isometry] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 3 4 it integrals and it isometry, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 3 4 it integrals and it isometry connected to the research question.

### Numerical bridge

For 3 4 it integrals and it isometry, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 3 4 it integrals and it isometry is one unit, while the relative change is $1/9=0.1111$.
For 3 4 it integrals and it isometry, this distinction matters whenever scale or units affect interpretation.

For 3 4 it integrals and it isometry, the hand calculation is

$$

\Delta x=(10)-9=1.

$$

For 3 4 it integrals and it isometry, the limiting case is obtained by setting the perturbation to zero.
The expected output for 3 4 it integrals and it isometry is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 3 4 it integrals and it isometry, record the sampling frequency and timezone before calculating.
For 3 4 it integrals and it isometry, record whether observations are synthetic, historical, or live.
For 3 4 it integrals and it isometry, state whether parameters are known, estimated, or calibrated.
For 3 4 it integrals and it isometry, state which data were available at the decision timestamp.
For 3 4 it integrals and it isometry, declare the currency, unit scale, and annualization convention.
For 3 4 it integrals and it isometry, distinguish a conditional model statement from an empirical claim.
For 3 4 it integrals and it isometry, write the boundary case that should be true at zero exposure.
For 3 4 it integrals and it isometry, write the perturbation whose direction has a known interpretation.
For 3 4 it integrals and it isometry, store the configuration and random seed when randomness is used.
For 3 4 it integrals and it isometry, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 3 4 it integrals and it isometry | Failure signal | 3 4 it integrals and it isometry |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 3 4 it integrals and it isometry |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 3 4 it integrals and it isometry |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 3 4 it integrals and it isometry |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 3 4 it integrals and it isometry |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 3 4 it integrals and it isometry |

### Implementation bridge

For 3 4 it integrals and it isometry, connect the equation to the matching function under `src/quantxyz/`.
For 3 4 it integrals and it isometry, test one analytical value and one invalid input. For 3 4 it integrals and it isometry, compare
the library output with an independently written reference, not a copied expression.
For 3 4 it integrals and it isometry, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 3 4 it integrals and it isometry, a plausible result can still fail because the sample was revised after
the decision time. For 3 4 it integrals and it isometry, dependence can invalidate an independent-error
formula. For 3 4 it integrals and it isometry, omitted fees or constraints can reverse an economic conclusion.
For 3 4 it integrals and it isometry, a calibrated parameter can fit the sample while failing out of sample.
For 3 4 it integrals and it isometry, synthetic data can verify a code path but cannot prove a market edge.
For 3 4 it integrals and it isometry, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 3 4 it integrals and it isometry, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 3 4 it integrals and it isometry, recompute the example after increasing the reference input by 10%.
For 3 4 it integrals and it isometry, explain whether the absolute and relative conclusions agree. For
3 4 it integrals and it isometry, add a test for the zero-input boundary and one test for a non-finite value.
For 3 4 it integrals and it isometry, finish with one sentence describing what this note does not prove.

## Additional worked checks for 3.4 Itô integrals and Itô isometry

For 3 4 it integrals and it isometry, calculate the output with the reference input and write the unit beside the result.
For 3 4 it integrals and it isometry, repeat the calculation after increasing the first input by one percent.
For 3 4 it integrals and it isometry, compare the absolute response with the response measured in relative units.
For 3 4 it integrals and it isometry, identify the parameter that controls scale and the parameter that controls direction.
For 3 4 it integrals and it isometry, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 3 4 it integrals and it isometry, verify that the data timestamp precedes the decision timestamp.
For 3 4 it integrals and it isometry, test a zero-exposure case and record the expected limiting value.
For 3 4 it integrals and it isometry, test a negative or invalid input and require an explicit failure.
For 3 4 it integrals and it isometry, inspect whether rounding changes the sign of the final quantity.
For 3 4 it integrals and it isometry, preserve the unrounded intermediate value in the notebook output.
For 3 4 it integrals and it isometry, compare the implementation with a second independently written calculation.
For 3 4 it integrals and it isometry, report the tolerance before comparing floating-point values.
For 3 4 it integrals and it isometry, record the random seed only when a random draw is actually used.
For 3 4 it integrals and it isometry, document the sample frequency and timezone in the experiment metadata.
For 3 4 it integrals and it isometry, distinguish a model assumption from a fact observed in data.
For 3 4 it integrals and it isometry, explain which failure mode would make the formula economically misleading.
For 3 4 it integrals and it isometry, add a sensitivity row for a small positive perturbation.
For 3 4 it integrals and it isometry, add a sensitivity row for a small negative perturbation.
For 3 4 it integrals and it isometry, verify that units remain consistent after annualization or rescaling.
For 3 4 it integrals and it isometry, state whether dependence between observations changes the uncertainty calculation.
For 3 4 it integrals and it isometry, identify a possible look-ahead path and the timestamp check that blocks it.
For 3 4 it integrals and it isometry, identify a possible survivorship path and the universe check that blocks it.
For 3 4 it integrals and it isometry, state what synthetic data can test and what it cannot establish.
For 3 4 it integrals and it isometry, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 3 4 it integrals and it isometry, write one unit test for a known analytical value.
For 3 4 it integrals and it isometry, write one invariant test for a boundary or conservation relationship.
For 3 4 it integrals and it isometry, write one negative test for malformed input.
For 3 4 it integrals and it isometry, store the configuration hash beside the output artifact.
For 3 4 it integrals and it isometry, reproduce the calculation from a clean checkout before interpreting it.
For 3 4 it integrals and it isometry, finish by stating the evidence threshold required for a stronger claim.
