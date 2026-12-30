# 7.2 Duration, convexity, and DV01

## Intuition and definition

Duration is the first derivative of price with respect to yield; convexity is
the second derivative. For continuously compounded yield $y$,

$$D_M=-\frac{1}{P}\frac{dP}{dy},\qquad K=\frac{1}{P}\frac{d^2P}{dy^2}.$$

The money sensitivity for a one-basis-point move is
$DV01=-dP/dy\times0.0001$.

## Complete derivation and numbers

For a two-year cash-flow vector $(5,105)$ at $y=0.04$, the price is
$P=5e^{-0.04}+105e^{-0.08}=101.731164$. The duration numerator is
$5e^{-0.04}+2(105e^{-0.08})=198.658381$, hence
$D_M=198.658381/101.731164=1.952778$.

The convexity numerator is $5e^{-0.04}+4(105e^{-0.08})=392.512815$, so
$K=392.512815/101.731164=3.858989$. For $\Delta y=0.001$,

$$\Delta P\approx-101.731164(1.952778)(0.001)+\tfrac12(101.731164)(3.858989)(0.001)^2=-0.196324.$$

## Python parity check

```python
from quantxyz.instruments.bonds import macaulay_duration, convexity, present_value

cashflows = [5.0, 105.0]
price = present_value(cashflows, 0.04)
assert abs(price - 101.731164) < 1e-5
assert abs(macaulay_duration(cashflows, 0.04) - 1.952778) < 1e-5
assert convexity(cashflows, 0.04) > 0
```

## Limitations

One duration is a parallel-shift approximation. Callable bonds and curves with
non-parallel movements require key-rate or scenario sensitivities.

## Beginner bridge for 7.2 Duration, convexity, and DV01

The lesson on 7 2 duration convexity and dv01 asks which observable or state variable is being measured.
For 7 2 duration convexity and dv01, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 7 2 duration convexity and dv01 should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 7 2 duration convexity and dv01] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 7 2 duration convexity and dv01, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 7 2 duration convexity and dv01 connected to the research question.

### Numerical bridge

For 7 2 duration convexity and dv01, use a reference input of 6 units and a perturbed input of 7 units.
The absolute change for 7 2 duration convexity and dv01 is one unit, while the relative change is $1/6=0.1667$.
For 7 2 duration convexity and dv01, this distinction matters whenever scale or units affect interpretation.

For 7 2 duration convexity and dv01, the hand calculation is

$$
\Delta x=(7)-6=1.
$$

For 7 2 duration convexity and dv01, the limiting case is obtained by setting the perturbation to zero.
The expected output for 7 2 duration convexity and dv01 is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 7 2 duration convexity and dv01, record the sampling frequency and timezone before calculating.
For 7 2 duration convexity and dv01, record whether observations are synthetic, historical, or live.
For 7 2 duration convexity and dv01, state whether parameters are known, estimated, or calibrated.
For 7 2 duration convexity and dv01, state which data were available at the decision timestamp.
For 7 2 duration convexity and dv01, declare the currency, unit scale, and annualization convention.
For 7 2 duration convexity and dv01, distinguish a conditional model statement from an empirical claim.
For 7 2 duration convexity and dv01, write the boundary case that should be true at zero exposure.
For 7 2 duration convexity and dv01, write the perturbation whose direction has a known interpretation.
For 7 2 duration convexity and dv01, store the configuration and random seed when randomness is used.
For 7 2 duration convexity and dv01, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 7 2 duration convexity and dv01 | Failure signal | 7 2 duration convexity and dv01 |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 7 2 duration convexity and dv01 |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 7 2 duration convexity and dv01 |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 7 2 duration convexity and dv01 |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 7 2 duration convexity and dv01 |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 7 2 duration convexity and dv01 |

### Implementation bridge

For 7 2 duration convexity and dv01, connect the equation to the matching function under `src/quantxyz/`.
For 7 2 duration convexity and dv01, test one analytical value and one invalid input. For 7 2 duration convexity and dv01, compare
the library output with an independently written reference, not a copied expression.
For 7 2 duration convexity and dv01, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 7 2 duration convexity and dv01, a plausible result can still fail because the sample was revised after
the decision time. For 7 2 duration convexity and dv01, dependence can invalidate an independent-error
formula. For 7 2 duration convexity and dv01, omitted fees or constraints can reverse an economic conclusion.
For 7 2 duration convexity and dv01, a calibrated parameter can fit the sample while failing out of sample.
For 7 2 duration convexity and dv01, synthetic data can verify a code path but cannot prove a market edge.
For 7 2 duration convexity and dv01, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 7 2 duration convexity and dv01, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 7 2 duration convexity and dv01, recompute the example after increasing the reference input by 10%.
For 7 2 duration convexity and dv01, explain whether the absolute and relative conclusions agree. For
7 2 duration convexity and dv01, add a test for the zero-input boundary and one test for a non-finite value.
For 7 2 duration convexity and dv01, finish with one sentence describing what this note does not prove.

## Additional worked checks for 7.2 Duration, convexity, and DV01

For 7 2 duration convexity and dv01, calculate the output with the reference input and write the unit beside the result.
For 7 2 duration convexity and dv01, repeat the calculation after increasing the first input by one percent.
For 7 2 duration convexity and dv01, compare the absolute response with the response measured in relative units.
For 7 2 duration convexity and dv01, identify the parameter that controls scale and the parameter that controls direction.
For 7 2 duration convexity and dv01, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 7 2 duration convexity and dv01, verify that the data timestamp precedes the decision timestamp.
For 7 2 duration convexity and dv01, test a zero-exposure case and record the expected limiting value.
For 7 2 duration convexity and dv01, test a negative or invalid input and require an explicit failure.
For 7 2 duration convexity and dv01, inspect whether rounding changes the sign of the final quantity.
For 7 2 duration convexity and dv01, preserve the unrounded intermediate value in the notebook output.
For 7 2 duration convexity and dv01, compare the implementation with a second independently written calculation.
For 7 2 duration convexity and dv01, report the tolerance before comparing floating-point values.
For 7 2 duration convexity and dv01, record the random seed only when a random draw is actually used.
For 7 2 duration convexity and dv01, document the sample frequency and timezone in the experiment metadata.
For 7 2 duration convexity and dv01, distinguish a model assumption from a fact observed in data.
For 7 2 duration convexity and dv01, explain which failure mode would make the formula economically misleading.
For 7 2 duration convexity and dv01, add a sensitivity row for a small positive perturbation.
For 7 2 duration convexity and dv01, add a sensitivity row for a small negative perturbation.
For 7 2 duration convexity and dv01, verify that units remain consistent after annualization or rescaling.
For 7 2 duration convexity and dv01, state whether dependence between observations changes the uncertainty calculation.
For 7 2 duration convexity and dv01, identify a possible look-ahead path and the timestamp check that blocks it.
For 7 2 duration convexity and dv01, identify a possible survivorship path and the universe check that blocks it.
For 7 2 duration convexity and dv01, state what synthetic data can test and what it cannot establish.
For 7 2 duration convexity and dv01, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 7 2 duration convexity and dv01, write one unit test for a known analytical value.
For 7 2 duration convexity and dv01, write one invariant test for a boundary or conservation relationship.
For 7 2 duration convexity and dv01, write one negative test for malformed input.
For 7 2 duration convexity and dv01, store the configuration hash beside the output artifact.
For 7 2 duration convexity and dv01, reproduce the calculation from a clean checkout before interpreting it.
For 7 2 duration convexity and dv01, finish by stating the evidence threshold required for a stronger claim.
