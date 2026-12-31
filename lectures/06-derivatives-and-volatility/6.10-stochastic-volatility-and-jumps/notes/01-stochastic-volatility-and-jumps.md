# 6.10 Stochastic volatility and jumps

## Intuition and prerequisites

Constant volatility cannot reproduce every smile or time-series feature. A
stochastic-volatility model lets variance evolve; a jump model adds discontinuous
returns. Both introduce parameters and model risk beyond BSM.

```mermaid
flowchart TD
    Spot[Spot diffusion] --> Return[Continuous return]
    Variance[Variance process] --> Return
    Jump[Poisson jump process] --> Return
    Return --> Pricing[Monte Carlo or characteristic function]
```

## Definitions and assumptions

The Heston model uses

$dS_t=rS_t\,dt+\sqrt{v_t}S_t\,dW_t^S,$

$$

dv_t=\kappa(\theta-v_t)\,dt+\xi\sqrt{v_t}\,dW_t^v,
\qquad dW_t^S\,dW_t^v=\rho\,dt.

$$

Merton's jump-diffusion adds compound Poisson jumps to the log return.

## Derivation and worked numbers

For a one-step Euler variance update with $v_0=0.04$, $\kappa=2$,
$\theta=0.04$, $\xi=0.3$, $\Delta t=1/252$, and a zero variance shock,

$v_1=v_0+2(0.04-0.04)/252=0.04.$

If one jump of size $J=-0.08$ occurs in a return with diffusion component
$0.01$, the log return is $0.01-0.08=-0.07$, a $6.76\%$ simple return because
$e^{-0.07}-1=-0.06760618$.

## Pitfalls and code bridge

Euler can produce negative variance, and jump intensity is not identifiable
from a short sample without strong assumptions. Calibration must specify the
measure, objective, constraints, and out-of-sample test. This track connects to
the existing typed pricing and calibration modules rather than claiming a
complete Heston production engine.

## Beginner bridge for 6.10 Stochastic volatility and jumps

The lesson on 6 10 stochastic volatility and jumps asks which observable or state variable is being measured.
For 6 10 stochastic volatility and jumps, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 10 stochastic volatility and jumps should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 10 stochastic volatility and jumps] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 10 stochastic volatility and jumps, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 10 stochastic volatility and jumps connected to the research question.

### Numerical bridge

For 6 10 stochastic volatility and jumps, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 6 10 stochastic volatility and jumps is one unit, while the relative change is $1/4=0.2500$.
For 6 10 stochastic volatility and jumps, this distinction matters whenever scale or units affect interpretation.

For 6 10 stochastic volatility and jumps, the hand calculation is

$$

\Delta x=(5)-4=1.

$$

For 6 10 stochastic volatility and jumps, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 10 stochastic volatility and jumps is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 10 stochastic volatility and jumps, record the sampling frequency and timezone before calculating.
For 6 10 stochastic volatility and jumps, record whether observations are synthetic, historical, or live.
For 6 10 stochastic volatility and jumps, state whether parameters are known, estimated, or calibrated.
For 6 10 stochastic volatility and jumps, state which data were available at the decision timestamp.
For 6 10 stochastic volatility and jumps, declare the currency, unit scale, and annualization convention.
For 6 10 stochastic volatility and jumps, distinguish a conditional model statement from an empirical claim.
For 6 10 stochastic volatility and jumps, write the boundary case that should be true at zero exposure.
For 6 10 stochastic volatility and jumps, write the perturbation whose direction has a known interpretation.
For 6 10 stochastic volatility and jumps, store the configuration and random seed when randomness is used.
For 6 10 stochastic volatility and jumps, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 10 stochastic volatility and jumps | Failure signal | 6 10 stochastic volatility and jumps |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 10 stochastic volatility and jumps |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 10 stochastic volatility and jumps |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 10 stochastic volatility and jumps |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 10 stochastic volatility and jumps |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 10 stochastic volatility and jumps |

### Implementation bridge

For 6 10 stochastic volatility and jumps, connect the equation to the matching function under `src/quantxyz/`.
For 6 10 stochastic volatility and jumps, test one analytical value and one invalid input. For 6 10 stochastic volatility and jumps, compare
the library output with an independently written reference, not a copied expression.
For 6 10 stochastic volatility and jumps, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 10 stochastic volatility and jumps, a plausible result can still fail because the sample was revised after
the decision time. For 6 10 stochastic volatility and jumps, dependence can invalidate an independent-error
formula. For 6 10 stochastic volatility and jumps, omitted fees or constraints can reverse an economic conclusion.
For 6 10 stochastic volatility and jumps, a calibrated parameter can fit the sample while failing out of sample.
For 6 10 stochastic volatility and jumps, synthetic data can verify a code path but cannot prove a market edge.
For 6 10 stochastic volatility and jumps, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 10 stochastic volatility and jumps, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 10 stochastic volatility and jumps, recompute the example after increasing the reference input by 10%.
For 6 10 stochastic volatility and jumps, explain whether the absolute and relative conclusions agree. For
6 10 stochastic volatility and jumps, add a test for the zero-input boundary and one test for a non-finite value.
For 6 10 stochastic volatility and jumps, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.10 Stochastic volatility and jumps

For 6 10 stochastic volatility and jumps, calculate the output with the reference input and write the unit beside the result.
For 6 10 stochastic volatility and jumps, repeat the calculation after increasing the first input by one percent.
For 6 10 stochastic volatility and jumps, compare the absolute response with the response measured in relative units.
For 6 10 stochastic volatility and jumps, identify the parameter that controls scale and the parameter that controls direction.
For 6 10 stochastic volatility and jumps, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 10 stochastic volatility and jumps, verify that the data timestamp precedes the decision timestamp.
For 6 10 stochastic volatility and jumps, test a zero-exposure case and record the expected limiting value.
For 6 10 stochastic volatility and jumps, test a negative or invalid input and require an explicit failure.
For 6 10 stochastic volatility and jumps, inspect whether rounding changes the sign of the final quantity.
For 6 10 stochastic volatility and jumps, preserve the unrounded intermediate value in the notebook output.
For 6 10 stochastic volatility and jumps, compare the implementation with a second independently written calculation.
For 6 10 stochastic volatility and jumps, report the tolerance before comparing floating-point values.
For 6 10 stochastic volatility and jumps, record the random seed only when a random draw is actually used.
For 6 10 stochastic volatility and jumps, document the sample frequency and timezone in the experiment metadata.
For 6 10 stochastic volatility and jumps, distinguish a model assumption from a fact observed in data.
For 6 10 stochastic volatility and jumps, explain which failure mode would make the formula economically misleading.
For 6 10 stochastic volatility and jumps, add a sensitivity row for a small positive perturbation.
For 6 10 stochastic volatility and jumps, add a sensitivity row for a small negative perturbation.
For 6 10 stochastic volatility and jumps, verify that units remain consistent after annualization or rescaling.
For 6 10 stochastic volatility and jumps, state whether dependence between observations changes the uncertainty calculation.
For 6 10 stochastic volatility and jumps, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 10 stochastic volatility and jumps, identify a possible survivorship path and the universe check that blocks it.
For 6 10 stochastic volatility and jumps, state what synthetic data can test and what it cannot establish.
For 6 10 stochastic volatility and jumps, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 10 stochastic volatility and jumps, write one unit test for a known analytical value.
For 6 10 stochastic volatility and jumps, write one invariant test for a boundary or conservation relationship.
For 6 10 stochastic volatility and jumps, write one negative test for malformed input.
For 6 10 stochastic volatility and jumps, store the configuration hash beside the output artifact.
For 6 10 stochastic volatility and jumps, reproduce the calculation from a clean checkout before interpreting it.
For 6 10 stochastic volatility and jumps, finish by stating the evidence threshold required for a stronger claim.
