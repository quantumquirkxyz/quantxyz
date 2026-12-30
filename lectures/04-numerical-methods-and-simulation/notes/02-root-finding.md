# Root Finding: Brackets, Newton Steps, and Stopping Rules

## Intuition and assumptions

Calibration often asks for $f(x)=0$: an implied volatility is a root of model
price minus observed price. Bisection keeps a sign-changing bracket and is
robust. Newton--Raphson uses a local tangent and is faster near a simple root,
but can diverge when the derivative is small or the initial value is poor.

## Derivation

For a current value $x_k$, approximate $f$ by its tangent:

$$
f(x)\approx f(x_k)+f'(x_k)(x-x_k).
$$

Set the approximation to zero and solve for $x$:

$$
0=f(x_k)+f'(x_k)(x_{k+1}-x_k),
$$

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}.
$$

For $f(x)=x^2-2$, $x_0=1.5$ gives

$$
x_1=1.5-\frac{1.5^2-2}{2(1.5)}
=1.5-\frac{0.25}{3}=1.4166666667.
$$

The next residual is $1.4166666667^2-2=0.0069444445$, and the next iterate is

$$
x_2=1.4166666667-\frac{0.0069444445}{2(1.4166666667)}
=1.4142156863.
$$

The root is $\sqrt{2}=1.4142135624$. A robust implementation checks residual,
step size, derivative, iteration limit, and bracket validity.

## Beginner bridge for Root Finding: Brackets, Newton Steps, and Stopping Rules

The lesson on root finding brackets newton steps and stopping rules asks which observable or state variable is being measured.
For root finding brackets newton steps and stopping rules, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of root finding brackets newton steps and stopping rules should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for root finding brackets newton steps and stopping rules] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For root finding brackets newton steps and stopping rules, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for root finding brackets newton steps and stopping rules connected to the research question.

### Numerical bridge

For root finding brackets newton steps and stopping rules, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for root finding brackets newton steps and stopping rules is one unit, while the relative change is $1/3=0.3333$.
For root finding brackets newton steps and stopping rules, this distinction matters whenever scale or units affect interpretation.

For root finding brackets newton steps and stopping rules, the hand calculation is

$$
\Delta x=(4)-3=1.
$$

For root finding brackets newton steps and stopping rules, the limiting case is obtained by setting the perturbation to zero.
The expected output for root finding brackets newton steps and stopping rules is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For root finding brackets newton steps and stopping rules, record the sampling frequency and timezone before calculating.
For root finding brackets newton steps and stopping rules, record whether observations are synthetic, historical, or live.
For root finding brackets newton steps and stopping rules, state whether parameters are known, estimated, or calibrated.
For root finding brackets newton steps and stopping rules, state which data were available at the decision timestamp.
For root finding brackets newton steps and stopping rules, declare the currency, unit scale, and annualization convention.
For root finding brackets newton steps and stopping rules, distinguish a conditional model statement from an empirical claim.
For root finding brackets newton steps and stopping rules, write the boundary case that should be true at zero exposure.
For root finding brackets newton steps and stopping rules, write the perturbation whose direction has a known interpretation.
For root finding brackets newton steps and stopping rules, store the configuration and random seed when randomness is used.
For root finding brackets newton steps and stopping rules, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for root finding brackets newton steps and stopping rules | Failure signal | root finding brackets newton steps and stopping rules |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | root finding brackets newton steps and stopping rules |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | root finding brackets newton steps and stopping rules |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | root finding brackets newton steps and stopping rules |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | root finding brackets newton steps and stopping rules |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | root finding brackets newton steps and stopping rules |

### Implementation bridge

For root finding brackets newton steps and stopping rules, connect the equation to the matching function under `src/quantxyz/`.
For root finding brackets newton steps and stopping rules, test one analytical value and one invalid input. For root finding brackets newton steps and stopping rules, compare
the library output with an independently written reference, not a copied expression.
For root finding brackets newton steps and stopping rules, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For root finding brackets newton steps and stopping rules, a plausible result can still fail because the sample was revised after
the decision time. For root finding brackets newton steps and stopping rules, dependence can invalidate an independent-error
formula. For root finding brackets newton steps and stopping rules, omitted fees or constraints can reverse an economic conclusion.
For root finding brackets newton steps and stopping rules, a calibrated parameter can fit the sample while failing out of sample.
For root finding brackets newton steps and stopping rules, synthetic data can verify a code path but cannot prove a market edge.
For root finding brackets newton steps and stopping rules, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For root finding brackets newton steps and stopping rules, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For root finding brackets newton steps and stopping rules, recompute the example after increasing the reference input by 10%.
For root finding brackets newton steps and stopping rules, explain whether the absolute and relative conclusions agree. For
root finding brackets newton steps and stopping rules, add a test for the zero-input boundary and one test for a non-finite value.
For root finding brackets newton steps and stopping rules, finish with one sentence describing what this note does not prove.

## Additional worked checks for Root Finding: Brackets, Newton Steps, and Stopping Rules

For root finding brackets newton steps and stopping rules, calculate the output with the reference input and write the unit beside the result.
For root finding brackets newton steps and stopping rules, repeat the calculation after increasing the first input by one percent.
For root finding brackets newton steps and stopping rules, compare the absolute response with the response measured in relative units.
For root finding brackets newton steps and stopping rules, identify the parameter that controls scale and the parameter that controls direction.
For root finding brackets newton steps and stopping rules, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For root finding brackets newton steps and stopping rules, verify that the data timestamp precedes the decision timestamp.
For root finding brackets newton steps and stopping rules, test a zero-exposure case and record the expected limiting value.
For root finding brackets newton steps and stopping rules, test a negative or invalid input and require an explicit failure.
For root finding brackets newton steps and stopping rules, inspect whether rounding changes the sign of the final quantity.
For root finding brackets newton steps and stopping rules, preserve the unrounded intermediate value in the notebook output.
For root finding brackets newton steps and stopping rules, compare the implementation with a second independently written calculation.
For root finding brackets newton steps and stopping rules, report the tolerance before comparing floating-point values.
For root finding brackets newton steps and stopping rules, record the random seed only when a random draw is actually used.
For root finding brackets newton steps and stopping rules, document the sample frequency and timezone in the experiment metadata.
For root finding brackets newton steps and stopping rules, distinguish a model assumption from a fact observed in data.
For root finding brackets newton steps and stopping rules, explain which failure mode would make the formula economically misleading.
For root finding brackets newton steps and stopping rules, add a sensitivity row for a small positive perturbation.
For root finding brackets newton steps and stopping rules, add a sensitivity row for a small negative perturbation.
For root finding brackets newton steps and stopping rules, verify that units remain consistent after annualization or rescaling.
For root finding brackets newton steps and stopping rules, state whether dependence between observations changes the uncertainty calculation.
For root finding brackets newton steps and stopping rules, identify a possible look-ahead path and the timestamp check that blocks it.
For root finding brackets newton steps and stopping rules, identify a possible survivorship path and the universe check that blocks it.
For root finding brackets newton steps and stopping rules, state what synthetic data can test and what it cannot establish.
For root finding brackets newton steps and stopping rules, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For root finding brackets newton steps and stopping rules, write one unit test for a known analytical value.
For root finding brackets newton steps and stopping rules, write one invariant test for a boundary or conservation relationship.
For root finding brackets newton steps and stopping rules, write one negative test for malformed input.
For root finding brackets newton steps and stopping rules, store the configuration hash beside the output artifact.
For root finding brackets newton steps and stopping rules, reproduce the calculation from a clean checkout before interpreting it.
For root finding brackets newton steps and stopping rules, finish by stating the evidence threshold required for a stronger claim.
