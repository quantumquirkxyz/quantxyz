# 4.3 Quadrature and truncation error

## 1. Intuition and purpose

Quadrature approximates an integral from function values. In finance it appears
in expected-payoff integrals, Gaussian integration, and PDE boundary schemes.

## 2. Prerequisites and diagram

```mermaid
flowchart LR
    A[Function samples] --> B[Local polynomial approximation]
    B --> C[Weighted sum]
    C --> D[Integral estimate]
```

## 3. Rules and assumptions

On a uniform grid with spacing $h$, the composite trapezoid rule is

$$
T_h=h\left[\frac{f(a)+f(b)}{2}+\sum_{j=1}^{n-1}f(a+jh)\right].
$$

Composite Simpson's rule requires even $n$ and combines endpoint, odd, and even
weights.

## 4. Error idea

For a twice continuously differentiable function, the global trapezoid error is
proportional to $h^2$ under standard bounds. Simpson cancels more Taylor terms
and is typically fourth-order for sufficiently smooth functions.

## 5. Worked numbers

For $f(x)=x^2$ on $[0,1]$ with $n=2$, $h=0.5$:

$$
T_h=0.5\left[\frac{0+1}{2}+0.25\right]=0.5(0.75)=0.375.
$$

The exact integral is $1/3=0.3333333333$, so the absolute error is
$0.0416666667$.

## 6. Pitfalls

More grid points do not guarantee accuracy if the function is discontinuous or
poorly scaled. Compare against an analytic or manufactured solution.

## 7. Code bridge

Compare `composite_trapezoid` and `composite_simpson` on the same function and
report both estimate and absolute error.

## Beginner bridge for 4.3 Quadrature and truncation error

The lesson on 4 3 quadrature and truncation error asks which observable or state variable is being measured.
For 4 3 quadrature and truncation error, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 4 3 quadrature and truncation error should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 4 3 quadrature and truncation error] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 4 3 quadrature and truncation error, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 4 3 quadrature and truncation error connected to the research question.

### Numerical bridge

For 4 3 quadrature and truncation error, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 4 3 quadrature and truncation error is one unit, while the relative change is $1/4=0.2500$.
For 4 3 quadrature and truncation error, this distinction matters whenever scale or units affect interpretation.

For 4 3 quadrature and truncation error, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For 4 3 quadrature and truncation error, the limiting case is obtained by setting the perturbation to zero.
The expected output for 4 3 quadrature and truncation error is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 4 3 quadrature and truncation error, record the sampling frequency and timezone before calculating.
For 4 3 quadrature and truncation error, record whether observations are synthetic, historical, or live.
For 4 3 quadrature and truncation error, state whether parameters are known, estimated, or calibrated.
For 4 3 quadrature and truncation error, state which data were available at the decision timestamp.
For 4 3 quadrature and truncation error, declare the currency, unit scale, and annualization convention.
For 4 3 quadrature and truncation error, distinguish a conditional model statement from an empirical claim.
For 4 3 quadrature and truncation error, write the boundary case that should be true at zero exposure.
For 4 3 quadrature and truncation error, write the perturbation whose direction has a known interpretation.
For 4 3 quadrature and truncation error, store the configuration and random seed when randomness is used.
For 4 3 quadrature and truncation error, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 4 3 quadrature and truncation error | Failure signal | 4 3 quadrature and truncation error |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 4 3 quadrature and truncation error |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 4 3 quadrature and truncation error |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 4 3 quadrature and truncation error |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 4 3 quadrature and truncation error |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 4 3 quadrature and truncation error |

### Implementation bridge

For 4 3 quadrature and truncation error, connect the equation to the matching function under `src/quantxyz/`.
For 4 3 quadrature and truncation error, test one analytical value and one invalid input. For 4 3 quadrature and truncation error, compare
the library output with an independently written reference, not a copied expression.
For 4 3 quadrature and truncation error, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 4 3 quadrature and truncation error, a plausible result can still fail because the sample was revised after
the decision time. For 4 3 quadrature and truncation error, dependence can invalidate an independent-error
formula. For 4 3 quadrature and truncation error, omitted fees or constraints can reverse an economic conclusion.
For 4 3 quadrature and truncation error, a calibrated parameter can fit the sample while failing out of sample.
For 4 3 quadrature and truncation error, synthetic data can verify a code path but cannot prove a market edge.
For 4 3 quadrature and truncation error, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 4 3 quadrature and truncation error, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 4 3 quadrature and truncation error, recompute the example after increasing the reference input by 10%.
For 4 3 quadrature and truncation error, explain whether the absolute and relative conclusions agree. For
4 3 quadrature and truncation error, add a test for the zero-input boundary and one test for a non-finite value.
For 4 3 quadrature and truncation error, finish with one sentence describing what this note does not prove.

## Additional worked checks for 4.3 Quadrature and truncation error

For 4 3 quadrature and truncation error, calculate the output with the reference input and write the unit beside the result.
For 4 3 quadrature and truncation error, repeat the calculation after increasing the first input by one percent.
For 4 3 quadrature and truncation error, compare the absolute response with the response measured in relative units.
For 4 3 quadrature and truncation error, identify the parameter that controls scale and the parameter that controls direction.
For 4 3 quadrature and truncation error, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 4 3 quadrature and truncation error, verify that the data timestamp precedes the decision timestamp.
For 4 3 quadrature and truncation error, test a zero-exposure case and record the expected limiting value.
For 4 3 quadrature and truncation error, test a negative or invalid input and require an explicit failure.
For 4 3 quadrature and truncation error, inspect whether rounding changes the sign of the final quantity.
For 4 3 quadrature and truncation error, preserve the unrounded intermediate value in the notebook output.
For 4 3 quadrature and truncation error, compare the implementation with a second independently written calculation.
For 4 3 quadrature and truncation error, report the tolerance before comparing floating-point values.
For 4 3 quadrature and truncation error, record the random seed only when a random draw is actually used.
For 4 3 quadrature and truncation error, document the sample frequency and timezone in the experiment metadata.
For 4 3 quadrature and truncation error, distinguish a model assumption from a fact observed in data.
For 4 3 quadrature and truncation error, explain which failure mode would make the formula economically misleading.
For 4 3 quadrature and truncation error, add a sensitivity row for a small positive perturbation.
For 4 3 quadrature and truncation error, add a sensitivity row for a small negative perturbation.
For 4 3 quadrature and truncation error, verify that units remain consistent after annualization or rescaling.
For 4 3 quadrature and truncation error, state whether dependence between observations changes the uncertainty calculation.
For 4 3 quadrature and truncation error, identify a possible look-ahead path and the timestamp check that blocks it.
For 4 3 quadrature and truncation error, identify a possible survivorship path and the universe check that blocks it.
For 4 3 quadrature and truncation error, state what synthetic data can test and what it cannot establish.
For 4 3 quadrature and truncation error, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 4 3 quadrature and truncation error, write one unit test for a known analytical value.
For 4 3 quadrature and truncation error, write one invariant test for a boundary or conservation relationship.
For 4 3 quadrature and truncation error, write one negative test for malformed input.
For 4 3 quadrature and truncation error, store the configuration hash beside the output artifact.
For 4 3 quadrature and truncation error, reproduce the calculation from a clean checkout before interpreting it.
For 4 3 quadrature and truncation error, finish by stating the evidence threshold required for a stronger claim.
