# 6.6 Discrete delta hedging error

## Intuition and prerequisites

Continuous delta hedging is an ideal limit. A real hedge rebalances at discrete
times, so gamma, volatility mismatch, jumps, and costs leave residual P&L.

```mermaid
flowchart TD
    Start[Sell option] --> Delta[Compute delta]
    Delta --> Move[Underlying moves]
    Move --> Rebalance[Rebalance after a finite interval]
    Rebalance --> Residual[Residual P and L]
```

## Definitions and assumptions

For a short call, hold $\Delta_0$ shares and finance the remainder in cash.
Over $\Delta t$, the cash account grows at $e^{r\Delta t}$ and the hedge
portfolio is marked against the new option value.

## Derivation

If $C_0$ is the option value and $B_0=C_0-\Delta_0S_0$, then the hedge P&L is

$\Pi_{\Delta t}=B_0e^{r\Delta t}+\Delta_0S_{\Delta t}-C_{\Delta t}.$

Taylor expansion leaves approximately
$-\tfrac12\Gamma[(\Delta S)^2-\sigma^2S^2\Delta t]$ after the model's theta
and financing terms cancel.

## Worked numbers

For $S_0=100$, $S_{\Delta t}=102$, $K=100$, $T=1$, $\Delta t=1/252$,
$r=0.03$, and $\sigma=0.2$, the implementation computes a finite residual
from the exact BSM values. The sign cannot be inferred from gamma alone because
the realised move and time decay both enter the expression.

## Pitfalls and code bridge

A historical hedge P&L is not an arbitrage proof. Include spread, fees, market
impact, and jump risk before making a live claim. Use
`one_step_delta_hedge_pnl` in `src/quantxyz/pricing/hedging.py`.

## Beginner bridge for 6.6 Discrete delta hedging error

The lesson on 6 6 discrete delta hedging error asks which observable or state variable is being measured.
For 6 6 discrete delta hedging error, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 6 discrete delta hedging error should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 6 discrete delta hedging error] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 6 discrete delta hedging error, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 6 discrete delta hedging error connected to the research question.

### Numerical bridge

For 6 6 discrete delta hedging error, use a reference input of 7 units and a perturbed input of 8 units.
The absolute change for 6 6 discrete delta hedging error is one unit, while the relative change is $1/7=0.1429$.
For 6 6 discrete delta hedging error, this distinction matters whenever scale or units affect interpretation.

For 6 6 discrete delta hedging error, the hand calculation is

$$

\Delta x=(8)-7=1.

$$

For 6 6 discrete delta hedging error, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 6 discrete delta hedging error is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 6 discrete delta hedging error, record the sampling frequency and timezone before calculating.
For 6 6 discrete delta hedging error, record whether observations are synthetic, historical, or live.
For 6 6 discrete delta hedging error, state whether parameters are known, estimated, or calibrated.
For 6 6 discrete delta hedging error, state which data were available at the decision timestamp.
For 6 6 discrete delta hedging error, declare the currency, unit scale, and annualization convention.
For 6 6 discrete delta hedging error, distinguish a conditional model statement from an empirical claim.
For 6 6 discrete delta hedging error, write the boundary case that should be true at zero exposure.
For 6 6 discrete delta hedging error, write the perturbation whose direction has a known interpretation.
For 6 6 discrete delta hedging error, store the configuration and random seed when randomness is used.
For 6 6 discrete delta hedging error, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 6 discrete delta hedging error | Failure signal | 6 6 discrete delta hedging error |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 6 discrete delta hedging error |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 6 discrete delta hedging error |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 6 discrete delta hedging error |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 6 discrete delta hedging error |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 6 discrete delta hedging error |

### Implementation bridge

For 6 6 discrete delta hedging error, connect the equation to the matching function under `src/quantxyz/`.
For 6 6 discrete delta hedging error, test one analytical value and one invalid input. For 6 6 discrete delta hedging error, compare
the library output with an independently written reference, not a copied expression.
For 6 6 discrete delta hedging error, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 6 discrete delta hedging error, a plausible result can still fail because the sample was revised after
the decision time. For 6 6 discrete delta hedging error, dependence can invalidate an independent-error
formula. For 6 6 discrete delta hedging error, omitted fees or constraints can reverse an economic conclusion.
For 6 6 discrete delta hedging error, a calibrated parameter can fit the sample while failing out of sample.
For 6 6 discrete delta hedging error, synthetic data can verify a code path but cannot prove a market edge.
For 6 6 discrete delta hedging error, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 6 discrete delta hedging error, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 6 discrete delta hedging error, recompute the example after increasing the reference input by 10%.
For 6 6 discrete delta hedging error, explain whether the absolute and relative conclusions agree. For
6 6 discrete delta hedging error, add a test for the zero-input boundary and one test for a non-finite value.
For 6 6 discrete delta hedging error, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.6 Discrete delta hedging error

For 6 6 discrete delta hedging error, calculate the output with the reference input and write the unit beside the result.
For 6 6 discrete delta hedging error, repeat the calculation after increasing the first input by one percent.
For 6 6 discrete delta hedging error, compare the absolute response with the response measured in relative units.
For 6 6 discrete delta hedging error, identify the parameter that controls scale and the parameter that controls direction.
For 6 6 discrete delta hedging error, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 6 discrete delta hedging error, verify that the data timestamp precedes the decision timestamp.
For 6 6 discrete delta hedging error, test a zero-exposure case and record the expected limiting value.
For 6 6 discrete delta hedging error, test a negative or invalid input and require an explicit failure.
For 6 6 discrete delta hedging error, inspect whether rounding changes the sign of the final quantity.
For 6 6 discrete delta hedging error, preserve the unrounded intermediate value in the notebook output.
For 6 6 discrete delta hedging error, compare the implementation with a second independently written calculation.
For 6 6 discrete delta hedging error, report the tolerance before comparing floating-point values.
For 6 6 discrete delta hedging error, record the random seed only when a random draw is actually used.
For 6 6 discrete delta hedging error, document the sample frequency and timezone in the experiment metadata.
For 6 6 discrete delta hedging error, distinguish a model assumption from a fact observed in data.
For 6 6 discrete delta hedging error, explain which failure mode would make the formula economically misleading.
For 6 6 discrete delta hedging error, add a sensitivity row for a small positive perturbation.
For 6 6 discrete delta hedging error, add a sensitivity row for a small negative perturbation.
For 6 6 discrete delta hedging error, verify that units remain consistent after annualization or rescaling.
For 6 6 discrete delta hedging error, state whether dependence between observations changes the uncertainty calculation.
For 6 6 discrete delta hedging error, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 6 discrete delta hedging error, identify a possible survivorship path and the universe check that blocks it.
For 6 6 discrete delta hedging error, state what synthetic data can test and what it cannot establish.
For 6 6 discrete delta hedging error, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 6 discrete delta hedging error, write one unit test for a known analytical value.
For 6 6 discrete delta hedging error, write one invariant test for a boundary or conservation relationship.
For 6 6 discrete delta hedging error, write one negative test for malformed input.
For 6 6 discrete delta hedging error, store the configuration hash beside the output artifact.
For 6 6 discrete delta hedging error, reproduce the calculation from a clean checkout before interpreting it.
For 6 6 discrete delta hedging error, finish by stating the evidence threshold required for a stronger claim.
