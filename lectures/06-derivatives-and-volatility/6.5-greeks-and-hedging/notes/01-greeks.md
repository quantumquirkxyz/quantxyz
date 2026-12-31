# 6.5 Greeks and hedging intuition

## Intuition and prerequisites

Greeks are partial derivatives of price. Delta measures spot exposure, gamma
measures curvature, vega measures volatility exposure, theta measures calendar
decay, and rho measures rate exposure.

```mermaid
flowchart LR
    Inputs[Spot, vol, time, rate] --> Price[Option value]
    Price --> Sensitivities[First and second derivatives]
    Sensitivities --> Hedge[Risk report and hedge]
```

## Definitions and assumptions

For a call, $\Delta=\partial V/\partial S$, $\Gamma=\partial^2V/\partial S^2$,
and $\mathrm{Vega}=\partial V/\partial\sigma$. Desk theta is
$\partial V/\partial t=-\partial V/\partial T$.

## Derivation

The second-order spot expansion is

$V(S+\Delta S)-V(S)\approx\Delta\Delta S+\tfrac12\Gamma(\Delta S)^2.$

The linear hedge removes the first term. Gamma remains, so discrete hedging
cannot eliminate all P&L when spot moves between rebalances.

## Worked numbers

At-the-money with $S=K=100$, $T=1$, $r=0.05$, and $\sigma=0.2$, the closed form
gives $\Delta=0.6368306512$ and $\Gamma=0.0187620173$. For $\Delta S=2$, the
second-order curvature contribution is
$0.5(0.0187620173)(2)^2=0.0375240346$ price units.

## Pitfalls and code bridge

Vega is commonly quoted per one volatility point or per 100 percentage points;
the code returns per unit volatility. Use `black_scholes_greeks` and
`black_scholes_vanna_volga` in the Greek tests.

## Beginner bridge for 6.5 Greeks and hedging intuition

The lesson on 6 5 greeks and hedging intuition asks which observable or state variable is being measured.
For 6 5 greeks and hedging intuition, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 5 greeks and hedging intuition should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 5 greeks and hedging intuition] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 5 greeks and hedging intuition, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 5 greeks and hedging intuition connected to the research question.

### Numerical bridge

For 6 5 greeks and hedging intuition, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 6 5 greeks and hedging intuition is one unit, while the relative change is $1/4=0.2500$.
For 6 5 greeks and hedging intuition, this distinction matters whenever scale or units affect interpretation.

For 6 5 greeks and hedging intuition, the hand calculation is

$$

\Delta x=(5)-4=1.

$$

For 6 5 greeks and hedging intuition, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 5 greeks and hedging intuition is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 5 greeks and hedging intuition, record the sampling frequency and timezone before calculating.
For 6 5 greeks and hedging intuition, record whether observations are synthetic, historical, or live.
For 6 5 greeks and hedging intuition, state whether parameters are known, estimated, or calibrated.
For 6 5 greeks and hedging intuition, state which data were available at the decision timestamp.
For 6 5 greeks and hedging intuition, declare the currency, unit scale, and annualization convention.
For 6 5 greeks and hedging intuition, distinguish a conditional model statement from an empirical claim.
For 6 5 greeks and hedging intuition, write the boundary case that should be true at zero exposure.
For 6 5 greeks and hedging intuition, write the perturbation whose direction has a known interpretation.
For 6 5 greeks and hedging intuition, store the configuration and random seed when randomness is used.
For 6 5 greeks and hedging intuition, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 5 greeks and hedging intuition | Failure signal | 6 5 greeks and hedging intuition |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 5 greeks and hedging intuition |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 5 greeks and hedging intuition |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 5 greeks and hedging intuition |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 5 greeks and hedging intuition |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 5 greeks and hedging intuition |

### Implementation bridge

For 6 5 greeks and hedging intuition, connect the equation to the matching function under `src/quantxyz/`.
For 6 5 greeks and hedging intuition, test one analytical value and one invalid input. For 6 5 greeks and hedging intuition, compare
the library output with an independently written reference, not a copied expression.
For 6 5 greeks and hedging intuition, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 5 greeks and hedging intuition, a plausible result can still fail because the sample was revised after
the decision time. For 6 5 greeks and hedging intuition, dependence can invalidate an independent-error
formula. For 6 5 greeks and hedging intuition, omitted fees or constraints can reverse an economic conclusion.
For 6 5 greeks and hedging intuition, a calibrated parameter can fit the sample while failing out of sample.
For 6 5 greeks and hedging intuition, synthetic data can verify a code path but cannot prove a market edge.
For 6 5 greeks and hedging intuition, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 5 greeks and hedging intuition, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 5 greeks and hedging intuition, recompute the example after increasing the reference input by 10%.
For 6 5 greeks and hedging intuition, explain whether the absolute and relative conclusions agree. For
6 5 greeks and hedging intuition, add a test for the zero-input boundary and one test for a non-finite value.
For 6 5 greeks and hedging intuition, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.5 Greeks and hedging intuition

For 6 5 greeks and hedging intuition, calculate the output with the reference input and write the unit beside the result.
For 6 5 greeks and hedging intuition, repeat the calculation after increasing the first input by one percent.
For 6 5 greeks and hedging intuition, compare the absolute response with the response measured in relative units.
For 6 5 greeks and hedging intuition, identify the parameter that controls scale and the parameter that controls direction.
For 6 5 greeks and hedging intuition, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 5 greeks and hedging intuition, verify that the data timestamp precedes the decision timestamp.
For 6 5 greeks and hedging intuition, test a zero-exposure case and record the expected limiting value.
For 6 5 greeks and hedging intuition, test a negative or invalid input and require an explicit failure.
For 6 5 greeks and hedging intuition, inspect whether rounding changes the sign of the final quantity.
For 6 5 greeks and hedging intuition, preserve the unrounded intermediate value in the notebook output.
For 6 5 greeks and hedging intuition, compare the implementation with a second independently written calculation.
For 6 5 greeks and hedging intuition, report the tolerance before comparing floating-point values.
For 6 5 greeks and hedging intuition, record the random seed only when a random draw is actually used.
For 6 5 greeks and hedging intuition, document the sample frequency and timezone in the experiment metadata.
For 6 5 greeks and hedging intuition, distinguish a model assumption from a fact observed in data.
For 6 5 greeks and hedging intuition, explain which failure mode would make the formula economically misleading.
For 6 5 greeks and hedging intuition, add a sensitivity row for a small positive perturbation.
For 6 5 greeks and hedging intuition, add a sensitivity row for a small negative perturbation.
For 6 5 greeks and hedging intuition, verify that units remain consistent after annualization or rescaling.
For 6 5 greeks and hedging intuition, state whether dependence between observations changes the uncertainty calculation.
For 6 5 greeks and hedging intuition, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 5 greeks and hedging intuition, identify a possible survivorship path and the universe check that blocks it.
For 6 5 greeks and hedging intuition, state what synthetic data can test and what it cannot establish.
For 6 5 greeks and hedging intuition, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 5 greeks and hedging intuition, write one unit test for a known analytical value.
For 6 5 greeks and hedging intuition, write one invariant test for a boundary or conservation relationship.
For 6 5 greeks and hedging intuition, write one negative test for malformed input.
For 6 5 greeks and hedging intuition, store the configuration hash beside the output artifact.
For 6 5 greeks and hedging intuition, reproduce the calculation from a clean checkout before interpreting it.
For 6 5 greeks and hedging intuition, finish by stating the evidence threshold required for a stronger claim.
