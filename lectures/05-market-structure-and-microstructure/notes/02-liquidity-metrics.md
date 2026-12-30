# Liquidity metrics: spread, depth, and impact

## Assumptions

The book is a deterministic snapshot, quantities are positive, and prices are
quote currency per asset. These metrics describe the snapshot and do not imply
that displayed liquidity will remain available.

For best bid $b=99$ and ask $a=101$, midpoint $m=(a+b)/2=100$ and quoted
spread $s=a-b=2$. The relative spread is $s/m=0.02$. If bid and ask sizes are
$q_b=4$ and $q_a=6$, imbalance is

$$I=\frac{q_b-q_a}{q_b+q_a}=\frac{4-6}{10}=-0.2.$$

For a market buy consuming $(2,3)$ units at prices $(101,102)$, notional is
$2(101)+3(102)=508$ and quantity is $5$. Thus VWAP is
$508/5=101.6$, with implementation shortfall relative to midpoint
$101.6-100=1.6$ quote currency per asset.

## References

O'Hara, M. (1995). *Market Microstructure Theory*. Blackwell.

## Beginner bridge for Liquidity metrics: spread, depth, and impact

The lesson on liquidity metrics spread depth and impact asks which observable or state variable is being measured.
For liquidity metrics spread depth and impact, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of liquidity metrics spread depth and impact should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for liquidity metrics spread depth and impact] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For liquidity metrics spread depth and impact, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for liquidity metrics spread depth and impact connected to the research question.

### Numerical bridge

For liquidity metrics spread depth and impact, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for liquidity metrics spread depth and impact is one unit, while the relative change is $1/5=0.2000$.
For liquidity metrics spread depth and impact, this distinction matters whenever scale or units affect interpretation.

For liquidity metrics spread depth and impact, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For liquidity metrics spread depth and impact, the limiting case is obtained by setting the perturbation to zero.
The expected output for liquidity metrics spread depth and impact is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For liquidity metrics spread depth and impact, record the sampling frequency and timezone before calculating.
For liquidity metrics spread depth and impact, record whether observations are synthetic, historical, or live.
For liquidity metrics spread depth and impact, state whether parameters are known, estimated, or calibrated.
For liquidity metrics spread depth and impact, state which data were available at the decision timestamp.
For liquidity metrics spread depth and impact, declare the currency, unit scale, and annualization convention.
For liquidity metrics spread depth and impact, distinguish a conditional model statement from an empirical claim.
For liquidity metrics spread depth and impact, write the boundary case that should be true at zero exposure.
For liquidity metrics spread depth and impact, write the perturbation whose direction has a known interpretation.
For liquidity metrics spread depth and impact, store the configuration and random seed when randomness is used.
For liquidity metrics spread depth and impact, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for liquidity metrics spread depth and impact | Failure signal | liquidity metrics spread depth and impact |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | liquidity metrics spread depth and impact |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | liquidity metrics spread depth and impact |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | liquidity metrics spread depth and impact |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | liquidity metrics spread depth and impact |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | liquidity metrics spread depth and impact |

### Implementation bridge

For liquidity metrics spread depth and impact, connect the equation to the matching function under `src/quantxyz/`.
For liquidity metrics spread depth and impact, test one analytical value and one invalid input. For liquidity metrics spread depth and impact, compare
the library output with an independently written reference, not a copied expression.
For liquidity metrics spread depth and impact, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For liquidity metrics spread depth and impact, a plausible result can still fail because the sample was revised after
the decision time. For liquidity metrics spread depth and impact, dependence can invalidate an independent-error
formula. For liquidity metrics spread depth and impact, omitted fees or constraints can reverse an economic conclusion.
For liquidity metrics spread depth and impact, a calibrated parameter can fit the sample while failing out of sample.
For liquidity metrics spread depth and impact, synthetic data can verify a code path but cannot prove a market edge.
For liquidity metrics spread depth and impact, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For liquidity metrics spread depth and impact, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For liquidity metrics spread depth and impact, recompute the example after increasing the reference input by 10%.
For liquidity metrics spread depth and impact, explain whether the absolute and relative conclusions agree. For
liquidity metrics spread depth and impact, add a test for the zero-input boundary and one test for a non-finite value.
For liquidity metrics spread depth and impact, finish with one sentence describing what this note does not prove.

## Additional worked checks for Liquidity metrics: spread, depth, and impact

For liquidity metrics spread depth and impact, calculate the output with the reference input and write the unit beside the result.
For liquidity metrics spread depth and impact, repeat the calculation after increasing the first input by one percent.
For liquidity metrics spread depth and impact, compare the absolute response with the response measured in relative units.
For liquidity metrics spread depth and impact, identify the parameter that controls scale and the parameter that controls direction.
For liquidity metrics spread depth and impact, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For liquidity metrics spread depth and impact, verify that the data timestamp precedes the decision timestamp.
For liquidity metrics spread depth and impact, test a zero-exposure case and record the expected limiting value.
For liquidity metrics spread depth and impact, test a negative or invalid input and require an explicit failure.
For liquidity metrics spread depth and impact, inspect whether rounding changes the sign of the final quantity.
For liquidity metrics spread depth and impact, preserve the unrounded intermediate value in the notebook output.
For liquidity metrics spread depth and impact, compare the implementation with a second independently written calculation.
For liquidity metrics spread depth and impact, report the tolerance before comparing floating-point values.
For liquidity metrics spread depth and impact, record the random seed only when a random draw is actually used.
For liquidity metrics spread depth and impact, document the sample frequency and timezone in the experiment metadata.
For liquidity metrics spread depth and impact, distinguish a model assumption from a fact observed in data.
For liquidity metrics spread depth and impact, explain which failure mode would make the formula economically misleading.
For liquidity metrics spread depth and impact, add a sensitivity row for a small positive perturbation.
For liquidity metrics spread depth and impact, add a sensitivity row for a small negative perturbation.
For liquidity metrics spread depth and impact, verify that units remain consistent after annualization or rescaling.
For liquidity metrics spread depth and impact, state whether dependence between observations changes the uncertainty calculation.
For liquidity metrics spread depth and impact, identify a possible look-ahead path and the timestamp check that blocks it.
For liquidity metrics spread depth and impact, identify a possible survivorship path and the universe check that blocks it.
For liquidity metrics spread depth and impact, state what synthetic data can test and what it cannot establish.
For liquidity metrics spread depth and impact, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For liquidity metrics spread depth and impact, write one unit test for a known analytical value.
For liquidity metrics spread depth and impact, write one invariant test for a boundary or conservation relationship.
For liquidity metrics spread depth and impact, write one negative test for malformed input.
For liquidity metrics spread depth and impact, store the configuration hash beside the output artifact.
For liquidity metrics spread depth and impact, reproduce the calculation from a clean checkout before interpreting it.
For liquidity metrics spread depth and impact, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Liquidity metrics: spread, depth, and impact

1. For liquidity metrics spread depth and impact, define the target before looking at any computed output.
2. For liquidity metrics spread depth and impact, write the input vector and preserve its ordering.
3. For liquidity metrics spread depth and impact, record whether each quantity is a level, return, rate, price, or probability.
4. For liquidity metrics spread depth and impact, state the time unit and the endpoint convention.
5. For liquidity metrics spread depth and impact, separate deterministic arithmetic from random sampling.
6. For liquidity metrics spread depth and impact, use a reference value that can be computed by hand.
7. For liquidity metrics spread depth and impact, calculate the numerator before calculating the denominator.
8. For liquidity metrics spread depth and impact, check the denominator is finite and non-zero.
9. For liquidity metrics spread depth and impact, retain sufficient precision for the final comparison.
10. For liquidity metrics spread depth and impact, compare the sign with the economic interpretation.
11. For liquidity metrics spread depth and impact, check the magnitude against a boundary case.
12. For liquidity metrics spread depth and impact, perturb the first input and record the directional response.
13. For liquidity metrics spread depth and impact, perturb the second input and record the directional response.
14. For liquidity metrics spread depth and impact, repeat the calculation with a different representation of the same input.
