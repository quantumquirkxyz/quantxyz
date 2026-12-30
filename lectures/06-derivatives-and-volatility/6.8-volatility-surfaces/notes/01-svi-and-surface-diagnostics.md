# 6.8 Volatility surfaces, SVI, and static diagnostics

## Intuition and prerequisites

An implied-volatility surface stores a volatility quote for each strike and
maturity. A smile is strike dependence; a term structure is maturity
dependence. SVI models one maturity slice through total variance.

```mermaid
flowchart TD
    Quotes[Price quotes] --> IV[Implied vols]
    IV --> Slice[Total variance slices]
    Slice --> SVI[SVI fit]
    SVI --> Checks[Calendar and convexity diagnostics]
```

## Definitions and assumptions

With log-moneyness $k=\ln(K/F)$, raw SVI is

$$w(k)=a+b[\rho(k-m)+\sqrt{(k-m)^2+\sigma^2}].$$

Here $w$ is total variance. A useful fit must also be tested for non-negative
variance, calendar monotonicity, and call-price convexity on the finite grid.

## Derivation

For observations $(k_i,w_i)$, least squares minimises

$$\min_{a,b,\rho,m,\sigma}\sum_i[w(k_i)-w_i]^2,$$

subject to $b\ge0$, $-1<\rho<1$, and $\sigma>0$. These constraints make the
parameterisation well-defined but do not by themselves guarantee global
no-arbitrage.

## Worked numbers

Take $a=0.02$, $b=0.18$, $\rho=-0.25$, $m=0.01$, $\sigma=0.30$, and $k=0$.
Then $k-m=-0.01$, $\sqrt{(-0.01)^2+0.30^2}=0.3001666204$, and the bracket is
$(-0.25)(-0.01)+0.3001666204=0.3026666204$. Hence
$w(0)=0.02+0.18(0.3026666204)=0.0744799917$.

## Pitfalls and code bridge

A fitted smile is not automatically arbitrage-free and interpolation can create
new violations. Use `SVIParameters`, `calibrate_raw_svi`, and
`diagnose_static_arbitrage`; record the finite grid and tolerance.

## Beginner bridge for 6.8 Volatility surfaces, SVI, and static diagnostics

The lesson on 6 8 volatility surfaces svi and static diagnostics asks which observable or state variable is being measured.
For 6 8 volatility surfaces svi and static diagnostics, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 8 volatility surfaces svi and static diagnostics should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 8 volatility surfaces svi and static diagnostics] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 8 volatility surfaces svi and static diagnostics, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 8 volatility surfaces svi and static diagnostics connected to the research question.

### Numerical bridge

For 6 8 volatility surfaces svi and static diagnostics, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 6 8 volatility surfaces svi and static diagnostics is one unit, while the relative change is $1/9=0.1111$.
For 6 8 volatility surfaces svi and static diagnostics, this distinction matters whenever scale or units affect interpretation.

For 6 8 volatility surfaces svi and static diagnostics, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 6 8 volatility surfaces svi and static diagnostics, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 8 volatility surfaces svi and static diagnostics is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 8 volatility surfaces svi and static diagnostics, record the sampling frequency and timezone before calculating.
For 6 8 volatility surfaces svi and static diagnostics, record whether observations are synthetic, historical, or live.
For 6 8 volatility surfaces svi and static diagnostics, state whether parameters are known, estimated, or calibrated.
For 6 8 volatility surfaces svi and static diagnostics, state which data were available at the decision timestamp.
For 6 8 volatility surfaces svi and static diagnostics, declare the currency, unit scale, and annualization convention.
For 6 8 volatility surfaces svi and static diagnostics, distinguish a conditional model statement from an empirical claim.
For 6 8 volatility surfaces svi and static diagnostics, write the boundary case that should be true at zero exposure.
For 6 8 volatility surfaces svi and static diagnostics, write the perturbation whose direction has a known interpretation.
For 6 8 volatility surfaces svi and static diagnostics, store the configuration and random seed when randomness is used.
For 6 8 volatility surfaces svi and static diagnostics, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 8 volatility surfaces svi and static diagnostics | Failure signal | 6 8 volatility surfaces svi and static diagnostics |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 8 volatility surfaces svi and static diagnostics |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 8 volatility surfaces svi and static diagnostics |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 8 volatility surfaces svi and static diagnostics |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 8 volatility surfaces svi and static diagnostics |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 8 volatility surfaces svi and static diagnostics |

### Implementation bridge

For 6 8 volatility surfaces svi and static diagnostics, connect the equation to the matching function under `src/quantxyz/`.
For 6 8 volatility surfaces svi and static diagnostics, test one analytical value and one invalid input. For 6 8 volatility surfaces svi and static diagnostics, compare
the library output with an independently written reference, not a copied expression.
For 6 8 volatility surfaces svi and static diagnostics, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 8 volatility surfaces svi and static diagnostics, a plausible result can still fail because the sample was revised after
the decision time. For 6 8 volatility surfaces svi and static diagnostics, dependence can invalidate an independent-error
formula. For 6 8 volatility surfaces svi and static diagnostics, omitted fees or constraints can reverse an economic conclusion.
For 6 8 volatility surfaces svi and static diagnostics, a calibrated parameter can fit the sample while failing out of sample.
For 6 8 volatility surfaces svi and static diagnostics, synthetic data can verify a code path but cannot prove a market edge.
For 6 8 volatility surfaces svi and static diagnostics, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 8 volatility surfaces svi and static diagnostics, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 8 volatility surfaces svi and static diagnostics, recompute the example after increasing the reference input by 10%.
For 6 8 volatility surfaces svi and static diagnostics, explain whether the absolute and relative conclusions agree. For
6 8 volatility surfaces svi and static diagnostics, add a test for the zero-input boundary and one test for a non-finite value.
For 6 8 volatility surfaces svi and static diagnostics, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.8 Volatility surfaces, SVI, and static diagnostics

For 6 8 volatility surfaces svi and static diagnostics, calculate the output with the reference input and write the unit beside the result.
For 6 8 volatility surfaces svi and static diagnostics, repeat the calculation after increasing the first input by one percent.
For 6 8 volatility surfaces svi and static diagnostics, compare the absolute response with the response measured in relative units.
For 6 8 volatility surfaces svi and static diagnostics, identify the parameter that controls scale and the parameter that controls direction.
For 6 8 volatility surfaces svi and static diagnostics, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 8 volatility surfaces svi and static diagnostics, verify that the data timestamp precedes the decision timestamp.
For 6 8 volatility surfaces svi and static diagnostics, test a zero-exposure case and record the expected limiting value.
For 6 8 volatility surfaces svi and static diagnostics, test a negative or invalid input and require an explicit failure.
For 6 8 volatility surfaces svi and static diagnostics, inspect whether rounding changes the sign of the final quantity.
For 6 8 volatility surfaces svi and static diagnostics, preserve the unrounded intermediate value in the notebook output.
For 6 8 volatility surfaces svi and static diagnostics, compare the implementation with a second independently written calculation.
For 6 8 volatility surfaces svi and static diagnostics, report the tolerance before comparing floating-point values.
For 6 8 volatility surfaces svi and static diagnostics, record the random seed only when a random draw is actually used.
For 6 8 volatility surfaces svi and static diagnostics, document the sample frequency and timezone in the experiment metadata.
For 6 8 volatility surfaces svi and static diagnostics, distinguish a model assumption from a fact observed in data.
For 6 8 volatility surfaces svi and static diagnostics, explain which failure mode would make the formula economically misleading.
For 6 8 volatility surfaces svi and static diagnostics, add a sensitivity row for a small positive perturbation.
For 6 8 volatility surfaces svi and static diagnostics, add a sensitivity row for a small negative perturbation.
For 6 8 volatility surfaces svi and static diagnostics, verify that units remain consistent after annualization or rescaling.
For 6 8 volatility surfaces svi and static diagnostics, state whether dependence between observations changes the uncertainty calculation.
For 6 8 volatility surfaces svi and static diagnostics, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 8 volatility surfaces svi and static diagnostics, identify a possible survivorship path and the universe check that blocks it.
For 6 8 volatility surfaces svi and static diagnostics, state what synthetic data can test and what it cannot establish.
For 6 8 volatility surfaces svi and static diagnostics, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 8 volatility surfaces svi and static diagnostics, write one unit test for a known analytical value.
For 6 8 volatility surfaces svi and static diagnostics, write one invariant test for a boundary or conservation relationship.
For 6 8 volatility surfaces svi and static diagnostics, write one negative test for malformed input.
For 6 8 volatility surfaces svi and static diagnostics, store the configuration hash beside the output artifact.
For 6 8 volatility surfaces svi and static diagnostics, reproduce the calculation from a clean checkout before interpreting it.
For 6 8 volatility surfaces svi and static diagnostics, finish by stating the evidence threshold required for a stronger claim.
