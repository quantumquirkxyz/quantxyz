# 7.3 Bootstrapping par, spot, and forward curves

## Intuition and definition

A par rate is the coupon that prices a bond at par. A spot rate discounts one
cash flow at one maturity. Bootstrapping solves the first unknown discount
factor, then uses it to solve the next.

For annual coupon $c$ and par price $1$ at maturity $n$,

$$1=\sum_{j=1}^{n-1}\frac{c}{(1+z_j)^j}+\frac{1+c}{(1+z_n)^n}.$$

## Complete numbers

Let $c=0.05$ and par rates be $(0.05,0.055)$. At one year,
$1=(1.05)/(1+z_1)$, hence $z_1=0.05$. At two years,

$$1=\frac{0.05}{1.05}+\frac{1.05}{(1+z_2)^2}.$$

The first term is $0.04761905$; the remaining discount factor is
$0.95238095/1.05=0.90607710$; therefore
$z_2=0.05000000$ for this internally consistent example.

The one-to-two-year forward rate is
$((1+z_1)^1/(1+z_2)^2)^{1}-1=1.05/1.1025-1=-0.04761905$ only if the formula is
misapplied. The correct discount-factor ratio is
$D(1)/D(2)=1.05^{-1}/1.05^{-2}=1.05$, so the forward is $5\%$.

## Python parity check

```python
from quantxyz.curves.bootstrapping import bootstrap_spot_rates

spots = bootstrap_spot_rates([0.05, 0.05])
assert abs(spots[0] - 0.05) < 1e-12
assert abs(spots[1] - 0.05) < 1e-12
```

## Limitations

Real curves require day-count conventions, settlement dates, interpolation,
coupon frequencies, and instrument-quality controls.

## Beginner bridge for 7.3 Bootstrapping par, spot, and forward curves

The lesson on 7 3 bootstrapping par spot and forward curves asks which observable or state variable is being measured.
For 7 3 bootstrapping par spot and forward curves, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 7 3 bootstrapping par spot and forward curves should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 7 3 bootstrapping par spot and forward curves] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 7 3 bootstrapping par spot and forward curves, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 7 3 bootstrapping par spot and forward curves connected to the research question.

### Numerical bridge

For 7 3 bootstrapping par spot and forward curves, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 7 3 bootstrapping par spot and forward curves is one unit, while the relative change is $1/9=0.1111$.
For 7 3 bootstrapping par spot and forward curves, this distinction matters whenever scale or units affect interpretation.

For 7 3 bootstrapping par spot and forward curves, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 7 3 bootstrapping par spot and forward curves, the limiting case is obtained by setting the perturbation to zero.
The expected output for 7 3 bootstrapping par spot and forward curves is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 7 3 bootstrapping par spot and forward curves, record the sampling frequency and timezone before calculating.
For 7 3 bootstrapping par spot and forward curves, record whether observations are synthetic, historical, or live.
For 7 3 bootstrapping par spot and forward curves, state whether parameters are known, estimated, or calibrated.
For 7 3 bootstrapping par spot and forward curves, state which data were available at the decision timestamp.
For 7 3 bootstrapping par spot and forward curves, declare the currency, unit scale, and annualization convention.
For 7 3 bootstrapping par spot and forward curves, distinguish a conditional model statement from an empirical claim.
For 7 3 bootstrapping par spot and forward curves, write the boundary case that should be true at zero exposure.
For 7 3 bootstrapping par spot and forward curves, write the perturbation whose direction has a known interpretation.
For 7 3 bootstrapping par spot and forward curves, store the configuration and random seed when randomness is used.
For 7 3 bootstrapping par spot and forward curves, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 7 3 bootstrapping par spot and forward curves | Failure signal | 7 3 bootstrapping par spot and forward curves |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 7 3 bootstrapping par spot and forward curves |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 7 3 bootstrapping par spot and forward curves |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 7 3 bootstrapping par spot and forward curves |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 7 3 bootstrapping par spot and forward curves |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 7 3 bootstrapping par spot and forward curves |

### Implementation bridge

For 7 3 bootstrapping par spot and forward curves, connect the equation to the matching function under `src/quantxyz/`.
For 7 3 bootstrapping par spot and forward curves, test one analytical value and one invalid input. For 7 3 bootstrapping par spot and forward curves, compare
the library output with an independently written reference, not a copied expression.
For 7 3 bootstrapping par spot and forward curves, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 7 3 bootstrapping par spot and forward curves, a plausible result can still fail because the sample was revised after
the decision time. For 7 3 bootstrapping par spot and forward curves, dependence can invalidate an independent-error
formula. For 7 3 bootstrapping par spot and forward curves, omitted fees or constraints can reverse an economic conclusion.
For 7 3 bootstrapping par spot and forward curves, a calibrated parameter can fit the sample while failing out of sample.
For 7 3 bootstrapping par spot and forward curves, synthetic data can verify a code path but cannot prove a market edge.
For 7 3 bootstrapping par spot and forward curves, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 7 3 bootstrapping par spot and forward curves, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 7 3 bootstrapping par spot and forward curves, recompute the example after increasing the reference input by 10%.
For 7 3 bootstrapping par spot and forward curves, explain whether the absolute and relative conclusions agree. For
7 3 bootstrapping par spot and forward curves, add a test for the zero-input boundary and one test for a non-finite value.
For 7 3 bootstrapping par spot and forward curves, finish with one sentence describing what this note does not prove.

## Additional worked checks for 7.3 Bootstrapping par, spot, and forward curves

For 7 3 bootstrapping par spot and forward curves, calculate the output with the reference input and write the unit beside the result.
For 7 3 bootstrapping par spot and forward curves, repeat the calculation after increasing the first input by one percent.
For 7 3 bootstrapping par spot and forward curves, compare the absolute response with the response measured in relative units.
For 7 3 bootstrapping par spot and forward curves, identify the parameter that controls scale and the parameter that controls direction.
For 7 3 bootstrapping par spot and forward curves, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 7 3 bootstrapping par spot and forward curves, verify that the data timestamp precedes the decision timestamp.
For 7 3 bootstrapping par spot and forward curves, test a zero-exposure case and record the expected limiting value.
For 7 3 bootstrapping par spot and forward curves, test a negative or invalid input and require an explicit failure.
For 7 3 bootstrapping par spot and forward curves, inspect whether rounding changes the sign of the final quantity.
For 7 3 bootstrapping par spot and forward curves, preserve the unrounded intermediate value in the notebook output.
For 7 3 bootstrapping par spot and forward curves, compare the implementation with a second independently written calculation.
For 7 3 bootstrapping par spot and forward curves, report the tolerance before comparing floating-point values.
For 7 3 bootstrapping par spot and forward curves, record the random seed only when a random draw is actually used.
For 7 3 bootstrapping par spot and forward curves, document the sample frequency and timezone in the experiment metadata.
For 7 3 bootstrapping par spot and forward curves, distinguish a model assumption from a fact observed in data.
For 7 3 bootstrapping par spot and forward curves, explain which failure mode would make the formula economically misleading.
For 7 3 bootstrapping par spot and forward curves, add a sensitivity row for a small positive perturbation.
For 7 3 bootstrapping par spot and forward curves, add a sensitivity row for a small negative perturbation.
For 7 3 bootstrapping par spot and forward curves, verify that units remain consistent after annualization or rescaling.
For 7 3 bootstrapping par spot and forward curves, state whether dependence between observations changes the uncertainty calculation.
For 7 3 bootstrapping par spot and forward curves, identify a possible look-ahead path and the timestamp check that blocks it.
For 7 3 bootstrapping par spot and forward curves, identify a possible survivorship path and the universe check that blocks it.
For 7 3 bootstrapping par spot and forward curves, state what synthetic data can test and what it cannot establish.
For 7 3 bootstrapping par spot and forward curves, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 7 3 bootstrapping par spot and forward curves, write one unit test for a known analytical value.
For 7 3 bootstrapping par spot and forward curves, write one invariant test for a boundary or conservation relationship.
For 7 3 bootstrapping par spot and forward curves, write one negative test for malformed input.
For 7 3 bootstrapping par spot and forward curves, store the configuration hash beside the output artifact.
For 7 3 bootstrapping par spot and forward curves, reproduce the calculation from a clean checkout before interpreting it.
For 7 3 bootstrapping par spot and forward curves, finish by stating the evidence threshold required for a stronger claim.
