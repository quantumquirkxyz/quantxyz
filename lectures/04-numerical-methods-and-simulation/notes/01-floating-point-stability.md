# Floating-Point Arithmetic and Numerical Stability

## Intuition

A computer stores a finite approximation to a real number. Arithmetic therefore
has rounding error, and an algebraically equivalent formula may be much safer
than another. This matters in finance because discount factors, tail
probabilities, and calibration residuals can involve subtraction of nearly equal
numbers.

## Definitions and assumptions

For a floating-point operation, the standard model is

$$
\operatorname{fl}(x\mathbin{\circ}y)=(x\mathbin{\circ}y)(1+\delta),
\qquad |\delta|\leq u,
$$

where $u$ is unit roundoff and $\circ$ is an operation that does not overflow or
underflow. This is an approximation model, not an exact law for exceptional
values.

## Worked calculation

Let $x=1.0000001$ and $y=1.0000000$. Direct subtraction is $x-y=0.0000001$.
If both numbers are first rounded to a coarse precision, the difference can
become zero even though the inputs differ. A stable alternative is to preserve
the small quantity symbolically or use a specialized function such as
`log1p(z)` for $\ln(1+z)$ when $z$ is close to zero.

For $z=10^{-8}$, the exact first-order approximation is

$$
\ln(1+z)=z-\frac{z^2}{2}+O(z^3)
=0.00000001-0.00000000000000005+O(10^{-24}).
$$

The error order is $z^2$, so the approximation is appropriate only after its
range and tolerance have been declared.

## Pitfalls and code bridge

Check units, finite values, condition numbers, and limiting cases. The numerical
modules expose deterministic routines that are tested against analytic answers.

## Beginner bridge for Floating-Point Arithmetic and Numerical Stability

The lesson on floating point arithmetic and numerical stability asks which observable or state variable is being measured.
For floating point arithmetic and numerical stability, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of floating point arithmetic and numerical stability should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for floating point arithmetic and numerical stability] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For floating point arithmetic and numerical stability, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for floating point arithmetic and numerical stability connected to the research question.

### Numerical bridge

For floating point arithmetic and numerical stability, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for floating point arithmetic and numerical stability is one unit, while the relative change is $1/4=0.2500$.
For floating point arithmetic and numerical stability, this distinction matters whenever scale or units affect interpretation.

For floating point arithmetic and numerical stability, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For floating point arithmetic and numerical stability, the limiting case is obtained by setting the perturbation to zero.
The expected output for floating point arithmetic and numerical stability is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For floating point arithmetic and numerical stability, record the sampling frequency and timezone before calculating.
For floating point arithmetic and numerical stability, record whether observations are synthetic, historical, or live.
For floating point arithmetic and numerical stability, state whether parameters are known, estimated, or calibrated.
For floating point arithmetic and numerical stability, state which data were available at the decision timestamp.
For floating point arithmetic and numerical stability, declare the currency, unit scale, and annualization convention.
For floating point arithmetic and numerical stability, distinguish a conditional model statement from an empirical claim.
For floating point arithmetic and numerical stability, write the boundary case that should be true at zero exposure.
For floating point arithmetic and numerical stability, write the perturbation whose direction has a known interpretation.
For floating point arithmetic and numerical stability, store the configuration and random seed when randomness is used.
For floating point arithmetic and numerical stability, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for floating point arithmetic and numerical stability | Failure signal | floating point arithmetic and numerical stability |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | floating point arithmetic and numerical stability |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | floating point arithmetic and numerical stability |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | floating point arithmetic and numerical stability |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | floating point arithmetic and numerical stability |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | floating point arithmetic and numerical stability |

### Implementation bridge

For floating point arithmetic and numerical stability, connect the equation to the matching function under `src/quantxyz/`.
For floating point arithmetic and numerical stability, test one analytical value and one invalid input. For floating point arithmetic and numerical stability, compare
the library output with an independently written reference, not a copied expression.
For floating point arithmetic and numerical stability, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For floating point arithmetic and numerical stability, a plausible result can still fail because the sample was revised after
the decision time. For floating point arithmetic and numerical stability, dependence can invalidate an independent-error
formula. For floating point arithmetic and numerical stability, omitted fees or constraints can reverse an economic conclusion.
For floating point arithmetic and numerical stability, a calibrated parameter can fit the sample while failing out of sample.
For floating point arithmetic and numerical stability, synthetic data can verify a code path but cannot prove a market edge.
For floating point arithmetic and numerical stability, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For floating point arithmetic and numerical stability, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For floating point arithmetic and numerical stability, recompute the example after increasing the reference input by 10%.
For floating point arithmetic and numerical stability, explain whether the absolute and relative conclusions agree. For
floating point arithmetic and numerical stability, add a test for the zero-input boundary and one test for a non-finite value.
For floating point arithmetic and numerical stability, finish with one sentence describing what this note does not prove.

## Additional worked checks for Floating-Point Arithmetic and Numerical Stability

For floating point arithmetic and numerical stability, calculate the output with the reference input and write the unit beside the result.
For floating point arithmetic and numerical stability, repeat the calculation after increasing the first input by one percent.
For floating point arithmetic and numerical stability, compare the absolute response with the response measured in relative units.
For floating point arithmetic and numerical stability, identify the parameter that controls scale and the parameter that controls direction.
For floating point arithmetic and numerical stability, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For floating point arithmetic and numerical stability, verify that the data timestamp precedes the decision timestamp.
For floating point arithmetic and numerical stability, test a zero-exposure case and record the expected limiting value.
For floating point arithmetic and numerical stability, test a negative or invalid input and require an explicit failure.
For floating point arithmetic and numerical stability, inspect whether rounding changes the sign of the final quantity.
For floating point arithmetic and numerical stability, preserve the unrounded intermediate value in the notebook output.
For floating point arithmetic and numerical stability, compare the implementation with a second independently written calculation.
For floating point arithmetic and numerical stability, report the tolerance before comparing floating-point values.
For floating point arithmetic and numerical stability, record the random seed only when a random draw is actually used.
For floating point arithmetic and numerical stability, document the sample frequency and timezone in the experiment metadata.
For floating point arithmetic and numerical stability, distinguish a model assumption from a fact observed in data.
For floating point arithmetic and numerical stability, explain which failure mode would make the formula economically misleading.
For floating point arithmetic and numerical stability, add a sensitivity row for a small positive perturbation.
For floating point arithmetic and numerical stability, add a sensitivity row for a small negative perturbation.
For floating point arithmetic and numerical stability, verify that units remain consistent after annualization or rescaling.
For floating point arithmetic and numerical stability, state whether dependence between observations changes the uncertainty calculation.
For floating point arithmetic and numerical stability, identify a possible look-ahead path and the timestamp check that blocks it.
For floating point arithmetic and numerical stability, identify a possible survivorship path and the universe check that blocks it.
For floating point arithmetic and numerical stability, state what synthetic data can test and what it cannot establish.
For floating point arithmetic and numerical stability, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For floating point arithmetic and numerical stability, write one unit test for a known analytical value.
For floating point arithmetic and numerical stability, write one invariant test for a boundary or conservation relationship.
For floating point arithmetic and numerical stability, write one negative test for malformed input.
For floating point arithmetic and numerical stability, store the configuration hash beside the output artifact.
For floating point arithmetic and numerical stability, reproduce the calculation from a clean checkout before interpreting it.
For floating point arithmetic and numerical stability, finish by stating the evidence threshold required for a stronger claim.
