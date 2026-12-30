# 7.5 Vasicek short-rate model

## Intuition and definition

The Vasicek process pulls the short rate toward a long-run level while adding
Gaussian shocks:

$$dr_t=\kappa(\theta-r_t)dt+\sigma dW_t.$$

Its conditional mean is $\mathbb{E}[r_T\mid r_0]=\theta+(r_0-\theta)e^{-\kappa T}$.

## Complete numbers

Take $r_0=0.03$, $\theta=0.05$, $\kappa=0.5$, and $T=2$. Since $e^{-1}=0.36787944$,

$$\mathbb{E}[r_2]=0.05+(0.03-0.05)(0.36787944)=0.0426424112.$$

The mean moves toward $5\%$ but does not reach it in finite time. With
$\sigma=0.01$, the model's analytic bond-price function is available in the
library; it is not a market quote.

## Python parity check

```python
from quantxyz.curves.short_rate import vasicek_mean

assert abs(vasicek_mean(2.0, 0.03, 0.5, 0.05) - 0.0426424112) < 1e-10
```

## Limitations

Gaussian rates can become negative and constant parameters may fit poorly.
Calibration and stress testing are required before use.

## Beginner bridge for 7.5 Vasicek short-rate model

The lesson on 7 5 vasicek short rate model asks which observable or state variable is being measured.
For 7 5 vasicek short rate model, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 7 5 vasicek short rate model should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 7 5 vasicek short rate model] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 7 5 vasicek short rate model, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 7 5 vasicek short rate model connected to the research question.

### Numerical bridge

For 7 5 vasicek short rate model, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 7 5 vasicek short rate model is one unit, while the relative change is $1/9=0.1111$.
For 7 5 vasicek short rate model, this distinction matters whenever scale or units affect interpretation.

For 7 5 vasicek short rate model, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 7 5 vasicek short rate model, the limiting case is obtained by setting the perturbation to zero.
The expected output for 7 5 vasicek short rate model is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 7 5 vasicek short rate model, record the sampling frequency and timezone before calculating.
For 7 5 vasicek short rate model, record whether observations are synthetic, historical, or live.
For 7 5 vasicek short rate model, state whether parameters are known, estimated, or calibrated.
For 7 5 vasicek short rate model, state which data were available at the decision timestamp.
For 7 5 vasicek short rate model, declare the currency, unit scale, and annualization convention.
For 7 5 vasicek short rate model, distinguish a conditional model statement from an empirical claim.
For 7 5 vasicek short rate model, write the boundary case that should be true at zero exposure.
For 7 5 vasicek short rate model, write the perturbation whose direction has a known interpretation.
For 7 5 vasicek short rate model, store the configuration and random seed when randomness is used.
For 7 5 vasicek short rate model, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 7 5 vasicek short rate model | Failure signal | 7 5 vasicek short rate model |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 7 5 vasicek short rate model |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 7 5 vasicek short rate model |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 7 5 vasicek short rate model |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 7 5 vasicek short rate model |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 7 5 vasicek short rate model |

### Implementation bridge

For 7 5 vasicek short rate model, connect the equation to the matching function under `src/quantxyz/`.
For 7 5 vasicek short rate model, test one analytical value and one invalid input. For 7 5 vasicek short rate model, compare
the library output with an independently written reference, not a copied expression.
For 7 5 vasicek short rate model, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 7 5 vasicek short rate model, a plausible result can still fail because the sample was revised after
the decision time. For 7 5 vasicek short rate model, dependence can invalidate an independent-error
formula. For 7 5 vasicek short rate model, omitted fees or constraints can reverse an economic conclusion.
For 7 5 vasicek short rate model, a calibrated parameter can fit the sample while failing out of sample.
For 7 5 vasicek short rate model, synthetic data can verify a code path but cannot prove a market edge.
For 7 5 vasicek short rate model, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 7 5 vasicek short rate model, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 7 5 vasicek short rate model, recompute the example after increasing the reference input by 10%.
For 7 5 vasicek short rate model, explain whether the absolute and relative conclusions agree. For
7 5 vasicek short rate model, add a test for the zero-input boundary and one test for a non-finite value.
For 7 5 vasicek short rate model, finish with one sentence describing what this note does not prove.

## Additional worked checks for 7.5 Vasicek short-rate model

For 7 5 vasicek short rate model, calculate the output with the reference input and write the unit beside the result.
For 7 5 vasicek short rate model, repeat the calculation after increasing the first input by one percent.
For 7 5 vasicek short rate model, compare the absolute response with the response measured in relative units.
For 7 5 vasicek short rate model, identify the parameter that controls scale and the parameter that controls direction.
For 7 5 vasicek short rate model, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 7 5 vasicek short rate model, verify that the data timestamp precedes the decision timestamp.
For 7 5 vasicek short rate model, test a zero-exposure case and record the expected limiting value.
For 7 5 vasicek short rate model, test a negative or invalid input and require an explicit failure.
For 7 5 vasicek short rate model, inspect whether rounding changes the sign of the final quantity.
For 7 5 vasicek short rate model, preserve the unrounded intermediate value in the notebook output.
For 7 5 vasicek short rate model, compare the implementation with a second independently written calculation.
For 7 5 vasicek short rate model, report the tolerance before comparing floating-point values.
For 7 5 vasicek short rate model, record the random seed only when a random draw is actually used.
For 7 5 vasicek short rate model, document the sample frequency and timezone in the experiment metadata.
For 7 5 vasicek short rate model, distinguish a model assumption from a fact observed in data.
For 7 5 vasicek short rate model, explain which failure mode would make the formula economically misleading.
For 7 5 vasicek short rate model, add a sensitivity row for a small positive perturbation.
For 7 5 vasicek short rate model, add a sensitivity row for a small negative perturbation.
For 7 5 vasicek short rate model, verify that units remain consistent after annualization or rescaling.
For 7 5 vasicek short rate model, state whether dependence between observations changes the uncertainty calculation.
For 7 5 vasicek short rate model, identify a possible look-ahead path and the timestamp check that blocks it.
For 7 5 vasicek short rate model, identify a possible survivorship path and the universe check that blocks it.
For 7 5 vasicek short rate model, state what synthetic data can test and what it cannot establish.
For 7 5 vasicek short rate model, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 7 5 vasicek short rate model, write one unit test for a known analytical value.
For 7 5 vasicek short rate model, write one invariant test for a boundary or conservation relationship.
For 7 5 vasicek short rate model, write one negative test for malformed input.
For 7 5 vasicek short rate model, store the configuration hash beside the output artifact.
For 7 5 vasicek short rate model, reproduce the calculation from a clean checkout before interpreting it.
For 7 5 vasicek short rate model, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 7.5 Vasicek short-rate model

1. For 7 5 vasicek short rate model, define the target before looking at any computed output.
2. For 7 5 vasicek short rate model, write the input vector and preserve its ordering.
3. For 7 5 vasicek short rate model, record whether each quantity is a level, return, rate, price, or probability.
4. For 7 5 vasicek short rate model, state the time unit and the endpoint convention.
5. For 7 5 vasicek short rate model, separate deterministic arithmetic from random sampling.
6. For 7 5 vasicek short rate model, use a reference value that can be computed by hand.
7. For 7 5 vasicek short rate model, calculate the numerator before calculating the denominator.
8. For 7 5 vasicek short rate model, check the denominator is finite and non-zero.
9. For 7 5 vasicek short rate model, retain sufficient precision for the final comparison.
