# 4.2 Bracketing and Newton iteration

## 1. Intuition and purpose

Root finding solves $f(x)=0$. It appears in implied-volatility inversion,
calibration, and equilibrium calculations. Bisection trades speed for a
guaranteed shrinking bracket; Newton's method trades that guarantee for local
quadratic convergence.

## 2. Prerequisites and diagram

```mermaid
flowchart TD
    A[Initial bracket or guess] --> B[Evaluate residual]
    B --> C{Derivative available?}
    C -->|yes| D[Newton update]
    C -->|no| E[Bisection update]
    D --> F[Residual and step checks]
    E --> F
```

## 3. Definitions and assumptions

Newton uses a differentiable function and nonzero derivative near the root:

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}.
$$

Bisection assumes continuity and a sign-changing interval $[a,b]$.

## 4. Derivation

The tangent approximation is $f(x_k)+f'(x_k)(x-x_k)$. Setting it to zero and
solving for $x$ gives the Newton update above. Bisection takes
$m=(a+b)/2$ and retains the half interval whose endpoints have opposite signs.

## 5. Worked numbers

For $f(x)=x^2-2$ and $x_0=1.5$:

$$
x_1=1.5-\frac{2.25-2}{3}=1.4166666667.
$$

The next residual is $1.4166666667^2-2=0.0069444445$, so

$$
x_2=1.4166666667-\frac{0.0069444445}{2(1.4166666667)}=1.4142156863.
$$

## 6. Pitfalls

Stopping only on the step can accept a large residual on a flat function. Check
both residual and step, reject non-finite iterates, and impose a maximum count.

## 7. Code bridge

`quantxyz.numerics.newton` and `bisection` expose deterministic iteration counts.

## Beginner bridge for 4.2 Bracketing and Newton iteration

The lesson on 4 2 bracketing and newton iteration asks which observable or state variable is being measured.
For 4 2 bracketing and newton iteration, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 4 2 bracketing and newton iteration should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 4 2 bracketing and newton iteration] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 4 2 bracketing and newton iteration, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 4 2 bracketing and newton iteration connected to the research question.

### Numerical bridge

For 4 2 bracketing and newton iteration, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 4 2 bracketing and newton iteration is one unit, while the relative change is $1/5=0.2000$.
For 4 2 bracketing and newton iteration, this distinction matters whenever scale or units affect interpretation.

For 4 2 bracketing and newton iteration, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For 4 2 bracketing and newton iteration, the limiting case is obtained by setting the perturbation to zero.
The expected output for 4 2 bracketing and newton iteration is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 4 2 bracketing and newton iteration, record the sampling frequency and timezone before calculating.
For 4 2 bracketing and newton iteration, record whether observations are synthetic, historical, or live.
For 4 2 bracketing and newton iteration, state whether parameters are known, estimated, or calibrated.
For 4 2 bracketing and newton iteration, state which data were available at the decision timestamp.
For 4 2 bracketing and newton iteration, declare the currency, unit scale, and annualization convention.
For 4 2 bracketing and newton iteration, distinguish a conditional model statement from an empirical claim.
For 4 2 bracketing and newton iteration, write the boundary case that should be true at zero exposure.
For 4 2 bracketing and newton iteration, write the perturbation whose direction has a known interpretation.
For 4 2 bracketing and newton iteration, store the configuration and random seed when randomness is used.
For 4 2 bracketing and newton iteration, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 4 2 bracketing and newton iteration | Failure signal | 4 2 bracketing and newton iteration |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 4 2 bracketing and newton iteration |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 4 2 bracketing and newton iteration |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 4 2 bracketing and newton iteration |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 4 2 bracketing and newton iteration |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 4 2 bracketing and newton iteration |

### Implementation bridge

For 4 2 bracketing and newton iteration, connect the equation to the matching function under `src/quantxyz/`.
For 4 2 bracketing and newton iteration, test one analytical value and one invalid input. For 4 2 bracketing and newton iteration, compare
the library output with an independently written reference, not a copied expression.
For 4 2 bracketing and newton iteration, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 4 2 bracketing and newton iteration, a plausible result can still fail because the sample was revised after
the decision time. For 4 2 bracketing and newton iteration, dependence can invalidate an independent-error
formula. For 4 2 bracketing and newton iteration, omitted fees or constraints can reverse an economic conclusion.
For 4 2 bracketing and newton iteration, a calibrated parameter can fit the sample while failing out of sample.
For 4 2 bracketing and newton iteration, synthetic data can verify a code path but cannot prove a market edge.
For 4 2 bracketing and newton iteration, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 4 2 bracketing and newton iteration, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 4 2 bracketing and newton iteration, recompute the example after increasing the reference input by 10%.
For 4 2 bracketing and newton iteration, explain whether the absolute and relative conclusions agree. For
4 2 bracketing and newton iteration, add a test for the zero-input boundary and one test for a non-finite value.
For 4 2 bracketing and newton iteration, finish with one sentence describing what this note does not prove.

## Additional worked checks for 4.2 Bracketing and Newton iteration

For 4 2 bracketing and newton iteration, calculate the output with the reference input and write the unit beside the result.
For 4 2 bracketing and newton iteration, repeat the calculation after increasing the first input by one percent.
For 4 2 bracketing and newton iteration, compare the absolute response with the response measured in relative units.
For 4 2 bracketing and newton iteration, identify the parameter that controls scale and the parameter that controls direction.
For 4 2 bracketing and newton iteration, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 4 2 bracketing and newton iteration, verify that the data timestamp precedes the decision timestamp.
For 4 2 bracketing and newton iteration, test a zero-exposure case and record the expected limiting value.
For 4 2 bracketing and newton iteration, test a negative or invalid input and require an explicit failure.
For 4 2 bracketing and newton iteration, inspect whether rounding changes the sign of the final quantity.
For 4 2 bracketing and newton iteration, preserve the unrounded intermediate value in the notebook output.
For 4 2 bracketing and newton iteration, compare the implementation with a second independently written calculation.
For 4 2 bracketing and newton iteration, report the tolerance before comparing floating-point values.
For 4 2 bracketing and newton iteration, record the random seed only when a random draw is actually used.
For 4 2 bracketing and newton iteration, document the sample frequency and timezone in the experiment metadata.
For 4 2 bracketing and newton iteration, distinguish a model assumption from a fact observed in data.
For 4 2 bracketing and newton iteration, explain which failure mode would make the formula economically misleading.
For 4 2 bracketing and newton iteration, add a sensitivity row for a small positive perturbation.
For 4 2 bracketing and newton iteration, add a sensitivity row for a small negative perturbation.
For 4 2 bracketing and newton iteration, verify that units remain consistent after annualization or rescaling.
For 4 2 bracketing and newton iteration, state whether dependence between observations changes the uncertainty calculation.
For 4 2 bracketing and newton iteration, identify a possible look-ahead path and the timestamp check that blocks it.
For 4 2 bracketing and newton iteration, identify a possible survivorship path and the universe check that blocks it.
For 4 2 bracketing and newton iteration, state what synthetic data can test and what it cannot establish.
For 4 2 bracketing and newton iteration, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 4 2 bracketing and newton iteration, write one unit test for a known analytical value.
For 4 2 bracketing and newton iteration, write one invariant test for a boundary or conservation relationship.
For 4 2 bracketing and newton iteration, write one negative test for malformed input.
For 4 2 bracketing and newton iteration, store the configuration hash beside the output artifact.
For 4 2 bracketing and newton iteration, reproduce the calculation from a clean checkout before interpreting it.
For 4 2 bracketing and newton iteration, finish by stating the evidence threshold required for a stronger claim.
