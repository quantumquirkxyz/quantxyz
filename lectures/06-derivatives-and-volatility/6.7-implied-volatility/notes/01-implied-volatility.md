# 6.7 Implied-volatility inversion

## Intuition and prerequisites

Implied volatility is the model parameter that reproduces an option price. It
is a quote transformation, not a direct physical forecast of future variance.

```mermaid
flowchart LR
    Quote[Option price] --> Residual[Model price minus quote]
    Residual --> Solver[Bisection or Newton]
    Solver --> Sigma[Implied volatility]
```

## Definitions and assumptions

Let $f(\sigma)=V_{BS}(\sigma)-V_{mkt}$. For a valid European quote inside the
model bounds and $T>0$, BSM price is increasing in $\sigma$ and vega is positive.

## Derivation

Bisection maintains $f(\sigma_L)\le0\le f(\sigma_U)$ and sets
$\sigma_M=(\sigma_L+\sigma_U)/2$. Newton follows from

$$

\sigma_{n+1}=\sigma_n-\frac{f(\sigma_n)}{f'(\sigma_n)},
\qquad f'(\sigma)=\mathrm{Vega}(\sigma).

$$

The implementation uses Newton when the candidate remains inside the bracket;
otherwise it takes the bracket midpoint.

## Worked numbers

For the synthetic call price $10.4505835722$, a $0.30$ initial guess gives
$f(0.30)=3.7806712138$ and vega $37.9432933117$. Therefore
$\sigma_1=0.30-3.7806712138/37.9432933117=0.2003599613$. Repeating produces
$0.2000000169$ and then $0.2000000000$.

## Pitfalls and code bridge

Near expiry or deep out-of-the-money, vega can be small. Never fit an invalid
quote by widening bounds without recording the reason. Use
`implied_volatility_newton` in `src/quantxyz/pricing/volatility.py`.

## Beginner bridge for 6.7 Implied-volatility inversion

The lesson on 6 7 implied volatility inversion asks which observable or state variable is being measured.
For 6 7 implied volatility inversion, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 7 implied volatility inversion should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 7 implied volatility inversion] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 7 implied volatility inversion, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 7 implied volatility inversion connected to the research question.

### Numerical bridge

For 6 7 implied volatility inversion, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 6 7 implied volatility inversion is one unit, while the relative change is $1/4=0.2500$.
For 6 7 implied volatility inversion, this distinction matters whenever scale or units affect interpretation.

For 6 7 implied volatility inversion, the hand calculation is

$$

\Delta x=(5)-4=1.

$$

For 6 7 implied volatility inversion, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 7 implied volatility inversion is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 7 implied volatility inversion, record the sampling frequency and timezone before calculating.
For 6 7 implied volatility inversion, record whether observations are synthetic, historical, or live.
For 6 7 implied volatility inversion, state whether parameters are known, estimated, or calibrated.
For 6 7 implied volatility inversion, state which data were available at the decision timestamp.
For 6 7 implied volatility inversion, declare the currency, unit scale, and annualization convention.
For 6 7 implied volatility inversion, distinguish a conditional model statement from an empirical claim.
For 6 7 implied volatility inversion, write the boundary case that should be true at zero exposure.
For 6 7 implied volatility inversion, write the perturbation whose direction has a known interpretation.
For 6 7 implied volatility inversion, store the configuration and random seed when randomness is used.
For 6 7 implied volatility inversion, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 7 implied volatility inversion | Failure signal | 6 7 implied volatility inversion |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 7 implied volatility inversion |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 7 implied volatility inversion |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 7 implied volatility inversion |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 7 implied volatility inversion |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 7 implied volatility inversion |

### Implementation bridge

For 6 7 implied volatility inversion, connect the equation to the matching function under `src/quantxyz/`.
For 6 7 implied volatility inversion, test one analytical value and one invalid input. For 6 7 implied volatility inversion, compare
the library output with an independently written reference, not a copied expression.
For 6 7 implied volatility inversion, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 7 implied volatility inversion, a plausible result can still fail because the sample was revised after
the decision time. For 6 7 implied volatility inversion, dependence can invalidate an independent-error
formula. For 6 7 implied volatility inversion, omitted fees or constraints can reverse an economic conclusion.
For 6 7 implied volatility inversion, a calibrated parameter can fit the sample while failing out of sample.
For 6 7 implied volatility inversion, synthetic data can verify a code path but cannot prove a market edge.
For 6 7 implied volatility inversion, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 7 implied volatility inversion, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 7 implied volatility inversion, recompute the example after increasing the reference input by 10%.
For 6 7 implied volatility inversion, explain whether the absolute and relative conclusions agree. For
6 7 implied volatility inversion, add a test for the zero-input boundary and one test for a non-finite value.
For 6 7 implied volatility inversion, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.7 Implied-volatility inversion

For 6 7 implied volatility inversion, calculate the output with the reference input and write the unit beside the result.
For 6 7 implied volatility inversion, repeat the calculation after increasing the first input by one percent.
For 6 7 implied volatility inversion, compare the absolute response with the response measured in relative units.
For 6 7 implied volatility inversion, identify the parameter that controls scale and the parameter that controls direction.
For 6 7 implied volatility inversion, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 7 implied volatility inversion, verify that the data timestamp precedes the decision timestamp.
For 6 7 implied volatility inversion, test a zero-exposure case and record the expected limiting value.
For 6 7 implied volatility inversion, test a negative or invalid input and require an explicit failure.
For 6 7 implied volatility inversion, inspect whether rounding changes the sign of the final quantity.
For 6 7 implied volatility inversion, preserve the unrounded intermediate value in the notebook output.
For 6 7 implied volatility inversion, compare the implementation with a second independently written calculation.
For 6 7 implied volatility inversion, report the tolerance before comparing floating-point values.
For 6 7 implied volatility inversion, record the random seed only when a random draw is actually used.
For 6 7 implied volatility inversion, document the sample frequency and timezone in the experiment metadata.
For 6 7 implied volatility inversion, distinguish a model assumption from a fact observed in data.
For 6 7 implied volatility inversion, explain which failure mode would make the formula economically misleading.
For 6 7 implied volatility inversion, add a sensitivity row for a small positive perturbation.
For 6 7 implied volatility inversion, add a sensitivity row for a small negative perturbation.
For 6 7 implied volatility inversion, verify that units remain consistent after annualization or rescaling.
For 6 7 implied volatility inversion, state whether dependence between observations changes the uncertainty calculation.
For 6 7 implied volatility inversion, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 7 implied volatility inversion, identify a possible survivorship path and the universe check that blocks it.
For 6 7 implied volatility inversion, state what synthetic data can test and what it cannot establish.
For 6 7 implied volatility inversion, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 7 implied volatility inversion, write one unit test for a known analytical value.
For 6 7 implied volatility inversion, write one invariant test for a boundary or conservation relationship.
For 6 7 implied volatility inversion, write one negative test for malformed input.
For 6 7 implied volatility inversion, store the configuration hash beside the output artifact.
For 6 7 implied volatility inversion, reproduce the calculation from a clean checkout before interpreting it.
For 6 7 implied volatility inversion, finish by stating the evidence threshold required for a stronger claim.
