# GARCH(1,1) volatility recursion

## Assumptions

Returns are conditionally zero mean and the variance follows
$h_t=\omega+\alpha\epsilon_{t-1}^2+\beta h_{t-1}$, with
$\omega>0$, $\alpha,\beta\ge0$, and $\alpha+\beta<1$ for covariance stationarity.

Suppose $\omega=0.0001$, $\alpha=0.1$, $\beta=0.85$, $h_{t-1}=0.0004$, and
$\epsilon_{t-1}=0.02$. First, $\epsilon_{t-1}^2=0.0004$. Then

$$
h_t=0.0001+0.1(0.0004)+0.85(0.0004)
=0.0001+0.00004+0.00034=0.00048.
$$

The conditional volatility is $\sqrt{0.00048}=0.0219089$. The long-run variance
is $\omega/(1-\alpha-\beta)=0.0001/0.05=0.002$, under this parameterization.

## References

Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity.
*Journal of Econometrics*, 31(3), 307–327.

## Beginner bridge for GARCH(1,1) volatility recursion

The lesson on garch 1 1 volatility recursion asks which observable or state variable is being measured.
For garch 1 1 volatility recursion, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of garch 1 1 volatility recursion should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for garch 1 1 volatility recursion] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For garch 1 1 volatility recursion, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for garch 1 1 volatility recursion connected to the research question.

### Numerical bridge

For garch 1 1 volatility recursion, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for garch 1 1 volatility recursion is one unit, while the relative change is $1/10=0.1000$.
For garch 1 1 volatility recursion, this distinction matters whenever scale or units affect interpretation.

For garch 1 1 volatility recursion, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For garch 1 1 volatility recursion, the limiting case is obtained by setting the perturbation to zero.
The expected output for garch 1 1 volatility recursion is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For garch 1 1 volatility recursion, record the sampling frequency and timezone before calculating.
For garch 1 1 volatility recursion, record whether observations are synthetic, historical, or live.
For garch 1 1 volatility recursion, state whether parameters are known, estimated, or calibrated.
For garch 1 1 volatility recursion, state which data were available at the decision timestamp.
For garch 1 1 volatility recursion, declare the currency, unit scale, and annualization convention.
For garch 1 1 volatility recursion, distinguish a conditional model statement from an empirical claim.
For garch 1 1 volatility recursion, write the boundary case that should be true at zero exposure.
For garch 1 1 volatility recursion, write the perturbation whose direction has a known interpretation.
For garch 1 1 volatility recursion, store the configuration and random seed when randomness is used.
For garch 1 1 volatility recursion, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for garch 1 1 volatility recursion | Failure signal | garch 1 1 volatility recursion |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | garch 1 1 volatility recursion |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | garch 1 1 volatility recursion |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | garch 1 1 volatility recursion |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | garch 1 1 volatility recursion |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | garch 1 1 volatility recursion |

### Implementation bridge

For garch 1 1 volatility recursion, connect the equation to the matching function under `src/quantxyz/`.
For garch 1 1 volatility recursion, test one analytical value and one invalid input. For garch 1 1 volatility recursion, compare
the library output with an independently written reference, not a copied expression.
For garch 1 1 volatility recursion, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For garch 1 1 volatility recursion, a plausible result can still fail because the sample was revised after
the decision time. For garch 1 1 volatility recursion, dependence can invalidate an independent-error
formula. For garch 1 1 volatility recursion, omitted fees or constraints can reverse an economic conclusion.
For garch 1 1 volatility recursion, a calibrated parameter can fit the sample while failing out of sample.
For garch 1 1 volatility recursion, synthetic data can verify a code path but cannot prove a market edge.
For garch 1 1 volatility recursion, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For garch 1 1 volatility recursion, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For garch 1 1 volatility recursion, recompute the example after increasing the reference input by 10%.
For garch 1 1 volatility recursion, explain whether the absolute and relative conclusions agree. For
garch 1 1 volatility recursion, add a test for the zero-input boundary and one test for a non-finite value.
For garch 1 1 volatility recursion, finish with one sentence describing what this note does not prove.

## Additional worked checks for GARCH(1,1) volatility recursion

For garch 1 1 volatility recursion, calculate the output with the reference input and write the unit beside the result.
For garch 1 1 volatility recursion, repeat the calculation after increasing the first input by one percent.
For garch 1 1 volatility recursion, compare the absolute response with the response measured in relative units.
For garch 1 1 volatility recursion, identify the parameter that controls scale and the parameter that controls direction.
For garch 1 1 volatility recursion, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For garch 1 1 volatility recursion, verify that the data timestamp precedes the decision timestamp.
For garch 1 1 volatility recursion, test a zero-exposure case and record the expected limiting value.
For garch 1 1 volatility recursion, test a negative or invalid input and require an explicit failure.
For garch 1 1 volatility recursion, inspect whether rounding changes the sign of the final quantity.
For garch 1 1 volatility recursion, preserve the unrounded intermediate value in the notebook output.
For garch 1 1 volatility recursion, compare the implementation with a second independently written calculation.
For garch 1 1 volatility recursion, report the tolerance before comparing floating-point values.
For garch 1 1 volatility recursion, record the random seed only when a random draw is actually used.
For garch 1 1 volatility recursion, document the sample frequency and timezone in the experiment metadata.
For garch 1 1 volatility recursion, distinguish a model assumption from a fact observed in data.
For garch 1 1 volatility recursion, explain which failure mode would make the formula economically misleading.
For garch 1 1 volatility recursion, add a sensitivity row for a small positive perturbation.
For garch 1 1 volatility recursion, add a sensitivity row for a small negative perturbation.
For garch 1 1 volatility recursion, verify that units remain consistent after annualization or rescaling.
For garch 1 1 volatility recursion, state whether dependence between observations changes the uncertainty calculation.
For garch 1 1 volatility recursion, identify a possible look-ahead path and the timestamp check that blocks it.
For garch 1 1 volatility recursion, identify a possible survivorship path and the universe check that blocks it.
For garch 1 1 volatility recursion, state what synthetic data can test and what it cannot establish.
For garch 1 1 volatility recursion, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For garch 1 1 volatility recursion, write one unit test for a known analytical value.
For garch 1 1 volatility recursion, write one invariant test for a boundary or conservation relationship.
For garch 1 1 volatility recursion, write one negative test for malformed input.
For garch 1 1 volatility recursion, store the configuration hash beside the output artifact.
For garch 1 1 volatility recursion, reproduce the calculation from a clean checkout before interpreting it.
For garch 1 1 volatility recursion, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for GARCH(1,1) volatility recursion

1. For garch 1 1 volatility recursion, define the target before looking at any computed output.
2. For garch 1 1 volatility recursion, write the input vector and preserve its ordering.
3. For garch 1 1 volatility recursion, record whether each quantity is a level, return, rate, price, or probability.
4. For garch 1 1 volatility recursion, state the time unit and the endpoint convention.
5. For garch 1 1 volatility recursion, separate deterministic arithmetic from random sampling.
6. For garch 1 1 volatility recursion, use a reference value that can be computed by hand.
7. For garch 1 1 volatility recursion, calculate the numerator before calculating the denominator.
8. For garch 1 1 volatility recursion, check the denominator is finite and non-zero.
9. For garch 1 1 volatility recursion, retain sufficient precision for the final comparison.
10. For garch 1 1 volatility recursion, compare the sign with the economic interpretation.
11. For garch 1 1 volatility recursion, check the magnitude against a boundary case.
12. For garch 1 1 volatility recursion, perturb the first input and record the directional response.
13. For garch 1 1 volatility recursion, perturb the second input and record the directional response.
14. For garch 1 1 volatility recursion, repeat the calculation with a different representation of the same input.
15. For garch 1 1 volatility recursion, report the absolute difference from the reference calculation.
