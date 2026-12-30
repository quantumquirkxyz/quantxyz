# 4.8 Explicit finite differences for the heat equation

## 1. Intuition and purpose

Finite differences replace derivatives by local grid differences. This turns a
PDE into a recurrence or linear system. Heat and Black–Scholes equations are
useful laboratories for stability and convergence.

## 2. Prerequisites and diagram

```mermaid
flowchart TD
    A[Continuous PDE] --> B[Space and time grid]
    B --> C[Finite-difference stencil]
    C --> D[Explicit update]
    D --> E[Stability diagnostic]
```

## 3. Scheme and assumptions

For $u_t=\alpha u_{xx}$, use forward time and centered space:

$$
\frac{u_i^{n+1}-u_i^n}{\Delta t}
=\alpha\frac{u_{i+1}^n-2u_i^n+u_{i-1}^n}{\Delta x^2}.
$$

Rearranging gives

$$
u_i^{n+1}=(1-2\lambda)u_i^n+\lambda u_{i-1}^n+\lambda u_{i+1}^n,
\qquad \lambda=\frac{\alpha\Delta t}{\Delta x^2}.
$$

The standard stability restriction is $0\leq\lambda\leq1/2$.

## 4. Worked numbers

Let $\alpha=1$, $\Delta x=0.1$, and $\Delta t=0.002$. Then

$$
\lambda=\frac{1(0.002)}{0.1^2}=\frac{0.002}{0.01}=0.2.
$$

If the neighboring values are $u_{i-1}=1$, $u_i=2$, and $u_{i+1}=3$,

$$
u_i^{n+1}=0.6(2)+0.2(1)+0.2(3)=1.2+0.2+0.6=2.
$$

## 5. Pitfalls

An accurate stencil can still be unstable when the time step is too large.
Boundary conditions are part of the numerical problem, not an afterthought.

## 6. Code bridge

Compare grid refinement with an analytic heat solution or the Black–Scholes
reference implementation; report stability restrictions explicitly.

## Beginner bridge for 4.8 Explicit finite differences for the heat equation

The lesson on 4 8 explicit finite differences for the heat equation asks which observable or state variable is being measured.
For 4 8 explicit finite differences for the heat equation, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 4 8 explicit finite differences for the heat equation should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 4 8 explicit finite differences for the heat equation] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 4 8 explicit finite differences for the heat equation, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 4 8 explicit finite differences for the heat equation connected to the research question.

### Numerical bridge

For 4 8 explicit finite differences for the heat equation, use a reference input of 7 units and a perturbed input of 8 units.
The absolute change for 4 8 explicit finite differences for the heat equation is one unit, while the relative change is $1/7=0.1429$.
For 4 8 explicit finite differences for the heat equation, this distinction matters whenever scale or units affect interpretation.

For 4 8 explicit finite differences for the heat equation, the hand calculation is

$$
\Delta x=(8)-7=1.
$$

For 4 8 explicit finite differences for the heat equation, the limiting case is obtained by setting the perturbation to zero.
The expected output for 4 8 explicit finite differences for the heat equation is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 4 8 explicit finite differences for the heat equation, record the sampling frequency and timezone before calculating.
For 4 8 explicit finite differences for the heat equation, record whether observations are synthetic, historical, or live.
For 4 8 explicit finite differences for the heat equation, state whether parameters are known, estimated, or calibrated.
For 4 8 explicit finite differences for the heat equation, state which data were available at the decision timestamp.
For 4 8 explicit finite differences for the heat equation, declare the currency, unit scale, and annualization convention.
For 4 8 explicit finite differences for the heat equation, distinguish a conditional model statement from an empirical claim.
For 4 8 explicit finite differences for the heat equation, write the boundary case that should be true at zero exposure.
For 4 8 explicit finite differences for the heat equation, write the perturbation whose direction has a known interpretation.
For 4 8 explicit finite differences for the heat equation, store the configuration and random seed when randomness is used.
For 4 8 explicit finite differences for the heat equation, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 4 8 explicit finite differences for the heat equation | Failure signal | 4 8 explicit finite differences for the heat equation |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 4 8 explicit finite differences for the heat equation |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 4 8 explicit finite differences for the heat equation |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 4 8 explicit finite differences for the heat equation |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 4 8 explicit finite differences for the heat equation |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 4 8 explicit finite differences for the heat equation |

### Implementation bridge

For 4 8 explicit finite differences for the heat equation, connect the equation to the matching function under `src/quantxyz/`.
For 4 8 explicit finite differences for the heat equation, test one analytical value and one invalid input. For 4 8 explicit finite differences for the heat equation, compare
the library output with an independently written reference, not a copied expression.
For 4 8 explicit finite differences for the heat equation, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 4 8 explicit finite differences for the heat equation, a plausible result can still fail because the sample was revised after
the decision time. For 4 8 explicit finite differences for the heat equation, dependence can invalidate an independent-error
formula. For 4 8 explicit finite differences for the heat equation, omitted fees or constraints can reverse an economic conclusion.
For 4 8 explicit finite differences for the heat equation, a calibrated parameter can fit the sample while failing out of sample.
For 4 8 explicit finite differences for the heat equation, synthetic data can verify a code path but cannot prove a market edge.
For 4 8 explicit finite differences for the heat equation, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 4 8 explicit finite differences for the heat equation, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 4 8 explicit finite differences for the heat equation, recompute the example after increasing the reference input by 10%.
For 4 8 explicit finite differences for the heat equation, explain whether the absolute and relative conclusions agree. For
4 8 explicit finite differences for the heat equation, add a test for the zero-input boundary and one test for a non-finite value.
For 4 8 explicit finite differences for the heat equation, finish with one sentence describing what this note does not prove.

## Additional worked checks for 4.8 Explicit finite differences for the heat equation

For 4 8 explicit finite differences for the heat equation, calculate the output with the reference input and write the unit beside the result.
For 4 8 explicit finite differences for the heat equation, repeat the calculation after increasing the first input by one percent.
For 4 8 explicit finite differences for the heat equation, compare the absolute response with the response measured in relative units.
For 4 8 explicit finite differences for the heat equation, identify the parameter that controls scale and the parameter that controls direction.
For 4 8 explicit finite differences for the heat equation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 4 8 explicit finite differences for the heat equation, verify that the data timestamp precedes the decision timestamp.
For 4 8 explicit finite differences for the heat equation, test a zero-exposure case and record the expected limiting value.
For 4 8 explicit finite differences for the heat equation, test a negative or invalid input and require an explicit failure.
For 4 8 explicit finite differences for the heat equation, inspect whether rounding changes the sign of the final quantity.
For 4 8 explicit finite differences for the heat equation, preserve the unrounded intermediate value in the notebook output.
For 4 8 explicit finite differences for the heat equation, compare the implementation with a second independently written calculation.
For 4 8 explicit finite differences for the heat equation, report the tolerance before comparing floating-point values.
For 4 8 explicit finite differences for the heat equation, record the random seed only when a random draw is actually used.
For 4 8 explicit finite differences for the heat equation, document the sample frequency and timezone in the experiment metadata.
For 4 8 explicit finite differences for the heat equation, distinguish a model assumption from a fact observed in data.
For 4 8 explicit finite differences for the heat equation, explain which failure mode would make the formula economically misleading.
For 4 8 explicit finite differences for the heat equation, add a sensitivity row for a small positive perturbation.
For 4 8 explicit finite differences for the heat equation, add a sensitivity row for a small negative perturbation.
For 4 8 explicit finite differences for the heat equation, verify that units remain consistent after annualization or rescaling.
For 4 8 explicit finite differences for the heat equation, state whether dependence between observations changes the uncertainty calculation.
For 4 8 explicit finite differences for the heat equation, identify a possible look-ahead path and the timestamp check that blocks it.
For 4 8 explicit finite differences for the heat equation, identify a possible survivorship path and the universe check that blocks it.
For 4 8 explicit finite differences for the heat equation, state what synthetic data can test and what it cannot establish.
For 4 8 explicit finite differences for the heat equation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 4 8 explicit finite differences for the heat equation, write one unit test for a known analytical value.
For 4 8 explicit finite differences for the heat equation, write one invariant test for a boundary or conservation relationship.
For 4 8 explicit finite differences for the heat equation, write one negative test for malformed input.
For 4 8 explicit finite differences for the heat equation, store the configuration hash beside the output artifact.
For 4 8 explicit finite differences for the heat equation, reproduce the calculation from a clean checkout before interpreting it.
For 4 8 explicit finite differences for the heat equation, finish by stating the evidence threshold required for a stronger claim.
