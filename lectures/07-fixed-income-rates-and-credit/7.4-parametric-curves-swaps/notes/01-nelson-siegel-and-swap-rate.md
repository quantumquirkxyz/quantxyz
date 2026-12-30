# 7.4 Nelson–Siegel factors and a par swap rate

## Definition

The Nelson–Siegel zero-yield curve is

$$y(\tau)=\beta_0+\beta_1\frac{1-e^{-\tau/\lambda}}{\tau/\lambda}+\beta_2\left(\frac{1-e^{-\tau/\lambda}}{\tau/\lambda}-e^{-\tau/\lambda}\right).$$

$\beta_0$ controls long-run level, $\beta_1$ slope, $\beta_2$ curvature,
and $\lambda$ the location of the curvature hump.

## Complete numbers

Set $\beta_0=0.04$, $\beta_1=-0.01$, $\beta_2=0.02$, $\lambda=2$, and
$\tau=2$. Then $e^{-1}=0.36787944$ and
$A=(1-e^{-1})/1=0.63212056$. The curvature factor is
$A-e^{-1}=0.26424112$. Therefore

$$y(2)=0.04-0.01(0.63212056)+0.02(0.26424112)=0.0389636168.$$

More exactly, $0.04-0.0063212056+0.0052848224=0.0389636168$.

For a two-payment par swap with discount factors $D_1,D_2$, the fixed rate is
$K=(1-D_2)/(D_1+D_2)$; this follows by setting fixed-leg PV equal to the
floating-leg PV.

## Python parity check

```python
from math import exp

tau, lam = 2.0, 2.0
a = (1 - exp(-tau / lam)) / (tau / lam)
y = 0.04 - 0.01 * a + 0.02 * (a - exp(-tau / lam))
assert abs(y - 0.0389636168) < 1e-10
```

## Limitations

Parametric smoothness is a modelling choice; it can hide local market quotes.
Calibration residuals and instrument conventions must be reported.

## Beginner bridge for 7.4 Nelson–Siegel factors and a par swap rate

The lesson on 7 4 nelson siegel factors and a par swap rate asks which observable or state variable is being measured.
For 7 4 nelson siegel factors and a par swap rate, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 7 4 nelson siegel factors and a par swap rate should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 7 4 nelson siegel factors and a par swap rate] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 7 4 nelson siegel factors and a par swap rate, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 7 4 nelson siegel factors and a par swap rate connected to the research question.

### Numerical bridge

For 7 4 nelson siegel factors and a par swap rate, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 7 4 nelson siegel factors and a par swap rate is one unit, while the relative change is $1/5=0.2000$.
For 7 4 nelson siegel factors and a par swap rate, this distinction matters whenever scale or units affect interpretation.

For 7 4 nelson siegel factors and a par swap rate, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For 7 4 nelson siegel factors and a par swap rate, the limiting case is obtained by setting the perturbation to zero.
The expected output for 7 4 nelson siegel factors and a par swap rate is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 7 4 nelson siegel factors and a par swap rate, record the sampling frequency and timezone before calculating.
For 7 4 nelson siegel factors and a par swap rate, record whether observations are synthetic, historical, or live.
For 7 4 nelson siegel factors and a par swap rate, state whether parameters are known, estimated, or calibrated.
For 7 4 nelson siegel factors and a par swap rate, state which data were available at the decision timestamp.
For 7 4 nelson siegel factors and a par swap rate, declare the currency, unit scale, and annualization convention.
For 7 4 nelson siegel factors and a par swap rate, distinguish a conditional model statement from an empirical claim.
For 7 4 nelson siegel factors and a par swap rate, write the boundary case that should be true at zero exposure.
For 7 4 nelson siegel factors and a par swap rate, write the perturbation whose direction has a known interpretation.
For 7 4 nelson siegel factors and a par swap rate, store the configuration and random seed when randomness is used.
For 7 4 nelson siegel factors and a par swap rate, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 7 4 nelson siegel factors and a par swap rate | Failure signal | 7 4 nelson siegel factors and a par swap rate |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 7 4 nelson siegel factors and a par swap rate |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 7 4 nelson siegel factors and a par swap rate |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 7 4 nelson siegel factors and a par swap rate |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 7 4 nelson siegel factors and a par swap rate |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 7 4 nelson siegel factors and a par swap rate |

### Implementation bridge

For 7 4 nelson siegel factors and a par swap rate, connect the equation to the matching function under `src/quantxyz/`.
For 7 4 nelson siegel factors and a par swap rate, test one analytical value and one invalid input. For 7 4 nelson siegel factors and a par swap rate, compare
the library output with an independently written reference, not a copied expression.
For 7 4 nelson siegel factors and a par swap rate, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 7 4 nelson siegel factors and a par swap rate, a plausible result can still fail because the sample was revised after
the decision time. For 7 4 nelson siegel factors and a par swap rate, dependence can invalidate an independent-error
formula. For 7 4 nelson siegel factors and a par swap rate, omitted fees or constraints can reverse an economic conclusion.
For 7 4 nelson siegel factors and a par swap rate, a calibrated parameter can fit the sample while failing out of sample.
For 7 4 nelson siegel factors and a par swap rate, synthetic data can verify a code path but cannot prove a market edge.
For 7 4 nelson siegel factors and a par swap rate, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 7 4 nelson siegel factors and a par swap rate, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 7 4 nelson siegel factors and a par swap rate, recompute the example after increasing the reference input by 10%.
For 7 4 nelson siegel factors and a par swap rate, explain whether the absolute and relative conclusions agree. For
7 4 nelson siegel factors and a par swap rate, add a test for the zero-input boundary and one test for a non-finite value.
For 7 4 nelson siegel factors and a par swap rate, finish with one sentence describing what this note does not prove.

## Additional worked checks for 7.4 Nelson–Siegel factors and a par swap rate

For 7 4 nelson siegel factors and a par swap rate, calculate the output with the reference input and write the unit beside the result.
For 7 4 nelson siegel factors and a par swap rate, repeat the calculation after increasing the first input by one percent.
For 7 4 nelson siegel factors and a par swap rate, compare the absolute response with the response measured in relative units.
For 7 4 nelson siegel factors and a par swap rate, identify the parameter that controls scale and the parameter that controls direction.
For 7 4 nelson siegel factors and a par swap rate, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 7 4 nelson siegel factors and a par swap rate, verify that the data timestamp precedes the decision timestamp.
For 7 4 nelson siegel factors and a par swap rate, test a zero-exposure case and record the expected limiting value.
For 7 4 nelson siegel factors and a par swap rate, test a negative or invalid input and require an explicit failure.
For 7 4 nelson siegel factors and a par swap rate, inspect whether rounding changes the sign of the final quantity.
For 7 4 nelson siegel factors and a par swap rate, preserve the unrounded intermediate value in the notebook output.
For 7 4 nelson siegel factors and a par swap rate, compare the implementation with a second independently written calculation.
For 7 4 nelson siegel factors and a par swap rate, report the tolerance before comparing floating-point values.
For 7 4 nelson siegel factors and a par swap rate, record the random seed only when a random draw is actually used.
For 7 4 nelson siegel factors and a par swap rate, document the sample frequency and timezone in the experiment metadata.
For 7 4 nelson siegel factors and a par swap rate, distinguish a model assumption from a fact observed in data.
For 7 4 nelson siegel factors and a par swap rate, explain which failure mode would make the formula economically misleading.
For 7 4 nelson siegel factors and a par swap rate, add a sensitivity row for a small positive perturbation.
For 7 4 nelson siegel factors and a par swap rate, add a sensitivity row for a small negative perturbation.
For 7 4 nelson siegel factors and a par swap rate, verify that units remain consistent after annualization or rescaling.
For 7 4 nelson siegel factors and a par swap rate, state whether dependence between observations changes the uncertainty calculation.
For 7 4 nelson siegel factors and a par swap rate, identify a possible look-ahead path and the timestamp check that blocks it.
For 7 4 nelson siegel factors and a par swap rate, identify a possible survivorship path and the universe check that blocks it.
For 7 4 nelson siegel factors and a par swap rate, state what synthetic data can test and what it cannot establish.
For 7 4 nelson siegel factors and a par swap rate, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 7 4 nelson siegel factors and a par swap rate, write one unit test for a known analytical value.
For 7 4 nelson siegel factors and a par swap rate, write one invariant test for a boundary or conservation relationship.
For 7 4 nelson siegel factors and a par swap rate, write one negative test for malformed input.
For 7 4 nelson siegel factors and a par swap rate, store the configuration hash beside the output artifact.
For 7 4 nelson siegel factors and a par swap rate, reproduce the calculation from a clean checkout before interpreting it.
For 7 4 nelson siegel factors and a par swap rate, finish by stating the evidence threshold required for a stronger claim.
