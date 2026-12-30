# 4.1 Machine precision and cancellation

## 1. Intuition and purpose

Floating-point arithmetic stores nearby real numbers on a finite grid. Rounding
is usually small, but subtracting nearly equal quantities can destroy relative
accuracy. This matters for discount factors, finite differences, and tail-risk
calculations.

## 2. Prerequisites and diagram

Assume basic limits and relative error.

```mermaid
flowchart LR
    A[Exact real number] --> B[Rounded representation]
    B --> C[Arithmetic rounding]
    C --> D[Absolute and relative error]
```

## 3. Definitions

If $\widehat x$ approximates $x$, absolute error is $|\widehat x-x|$ and
relative error is $|\widehat x-x|/|x|$ when $x\ne0$. The unit roundoff $u$
depends on the format and bounds a basic relative rounding error away from
overflow, underflow, and subnormal edge cases.

## 4. Cancellation calculation

Let $x=1.000001$ and $y=1.000000$. The difference is $10^{-6}$. If both values
are rounded to six decimal places before subtraction, the result can be zero.
The absolute error is then $10^{-6}$ and the relative error of the difference is
$1$.

## 5. Stable logarithm example

For $z=10^{-8}$, direct evaluation of $\ln(1+z)$ can lose digits. The expansion

$$
\ln(1+z)=z-\frac{z^2}{2}+O(z^3)
=10^{-8}-\frac{10^{-16}}{2}+O(10^{-24})
$$

explains why `log1p(z)` is preferred for small $z$.

## 6. Pitfalls

Small absolute error is not necessarily small relative error. Condition numbers
describe sensitivity of a problem; stable algorithms avoid adding unnecessary
rounding amplification.

## 7. Code bridge

Use `quantxyz.numerics.condition_number` before trusting a linear solve.

## Beginner bridge for 4.1 Machine precision and cancellation

The lesson on 4 1 machine precision and cancellation asks which observable or state variable is being measured.
For 4 1 machine precision and cancellation, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 4 1 machine precision and cancellation should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 4 1 machine precision and cancellation] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 4 1 machine precision and cancellation, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 4 1 machine precision and cancellation connected to the research question.

### Numerical bridge

For 4 1 machine precision and cancellation, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 4 1 machine precision and cancellation is one unit, while the relative change is $1/9=0.1111$.
For 4 1 machine precision and cancellation, this distinction matters whenever scale or units affect interpretation.

For 4 1 machine precision and cancellation, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 4 1 machine precision and cancellation, the limiting case is obtained by setting the perturbation to zero.
The expected output for 4 1 machine precision and cancellation is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 4 1 machine precision and cancellation, record the sampling frequency and timezone before calculating.
For 4 1 machine precision and cancellation, record whether observations are synthetic, historical, or live.
For 4 1 machine precision and cancellation, state whether parameters are known, estimated, or calibrated.
For 4 1 machine precision and cancellation, state which data were available at the decision timestamp.
For 4 1 machine precision and cancellation, declare the currency, unit scale, and annualization convention.
For 4 1 machine precision and cancellation, distinguish a conditional model statement from an empirical claim.
For 4 1 machine precision and cancellation, write the boundary case that should be true at zero exposure.
For 4 1 machine precision and cancellation, write the perturbation whose direction has a known interpretation.
For 4 1 machine precision and cancellation, store the configuration and random seed when randomness is used.
For 4 1 machine precision and cancellation, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 4 1 machine precision and cancellation | Failure signal | 4 1 machine precision and cancellation |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 4 1 machine precision and cancellation |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 4 1 machine precision and cancellation |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 4 1 machine precision and cancellation |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 4 1 machine precision and cancellation |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 4 1 machine precision and cancellation |

### Implementation bridge

For 4 1 machine precision and cancellation, connect the equation to the matching function under `src/quantxyz/`.
For 4 1 machine precision and cancellation, test one analytical value and one invalid input. For 4 1 machine precision and cancellation, compare
the library output with an independently written reference, not a copied expression.
For 4 1 machine precision and cancellation, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 4 1 machine precision and cancellation, a plausible result can still fail because the sample was revised after
the decision time. For 4 1 machine precision and cancellation, dependence can invalidate an independent-error
formula. For 4 1 machine precision and cancellation, omitted fees or constraints can reverse an economic conclusion.
For 4 1 machine precision and cancellation, a calibrated parameter can fit the sample while failing out of sample.
For 4 1 machine precision and cancellation, synthetic data can verify a code path but cannot prove a market edge.
For 4 1 machine precision and cancellation, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 4 1 machine precision and cancellation, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 4 1 machine precision and cancellation, recompute the example after increasing the reference input by 10%.
For 4 1 machine precision and cancellation, explain whether the absolute and relative conclusions agree. For
4 1 machine precision and cancellation, add a test for the zero-input boundary and one test for a non-finite value.
For 4 1 machine precision and cancellation, finish with one sentence describing what this note does not prove.

## Additional worked checks for 4.1 Machine precision and cancellation

For 4 1 machine precision and cancellation, calculate the output with the reference input and write the unit beside the result.
For 4 1 machine precision and cancellation, repeat the calculation after increasing the first input by one percent.
For 4 1 machine precision and cancellation, compare the absolute response with the response measured in relative units.
For 4 1 machine precision and cancellation, identify the parameter that controls scale and the parameter that controls direction.
For 4 1 machine precision and cancellation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 4 1 machine precision and cancellation, verify that the data timestamp precedes the decision timestamp.
For 4 1 machine precision and cancellation, test a zero-exposure case and record the expected limiting value.
For 4 1 machine precision and cancellation, test a negative or invalid input and require an explicit failure.
For 4 1 machine precision and cancellation, inspect whether rounding changes the sign of the final quantity.
For 4 1 machine precision and cancellation, preserve the unrounded intermediate value in the notebook output.
For 4 1 machine precision and cancellation, compare the implementation with a second independently written calculation.
For 4 1 machine precision and cancellation, report the tolerance before comparing floating-point values.
For 4 1 machine precision and cancellation, record the random seed only when a random draw is actually used.
For 4 1 machine precision and cancellation, document the sample frequency and timezone in the experiment metadata.
For 4 1 machine precision and cancellation, distinguish a model assumption from a fact observed in data.
For 4 1 machine precision and cancellation, explain which failure mode would make the formula economically misleading.
For 4 1 machine precision and cancellation, add a sensitivity row for a small positive perturbation.
For 4 1 machine precision and cancellation, add a sensitivity row for a small negative perturbation.
For 4 1 machine precision and cancellation, verify that units remain consistent after annualization or rescaling.
For 4 1 machine precision and cancellation, state whether dependence between observations changes the uncertainty calculation.
For 4 1 machine precision and cancellation, identify a possible look-ahead path and the timestamp check that blocks it.
For 4 1 machine precision and cancellation, identify a possible survivorship path and the universe check that blocks it.
For 4 1 machine precision and cancellation, state what synthetic data can test and what it cannot establish.
For 4 1 machine precision and cancellation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 4 1 machine precision and cancellation, write one unit test for a known analytical value.
For 4 1 machine precision and cancellation, write one invariant test for a boundary or conservation relationship.
For 4 1 machine precision and cancellation, write one negative test for malformed input.
For 4 1 machine precision and cancellation, store the configuration hash beside the output artifact.
For 4 1 machine precision and cancellation, reproduce the calculation from a clean checkout before interpreting it.
For 4 1 machine precision and cancellation, finish by stating the evidence threshold required for a stronger claim.
