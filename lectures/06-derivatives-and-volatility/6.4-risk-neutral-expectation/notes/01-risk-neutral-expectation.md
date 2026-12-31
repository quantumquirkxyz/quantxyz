# 6.4 Risk-neutral expectation and the heat equation

## Intuition and prerequisites

Once the hedged PDE is known, pricing can be written as a discounted expected
payoff under a pricing measure. “Risk-neutral” means the drift used for pricing
is the financing rate, not that investors are literally risk neutral.

```mermaid
flowchart TD
    PDE[Pricing PDE] --> Measure[Equivalent pricing measure]
    Measure --> Distribution[Lognormal terminal distribution]
    Distribution --> Expectation[Discounted payoff expectation]
```

## Definitions and assumptions

Under $\mathbb Q$, $dS_t=(r-q)S_t\,dt+\sigma S_t\,dW_t^{\mathbb Q}$. For an integrable
European payoff $H(S_T)$,

$V_0=e^{-rT}\mathbb E^{\mathbb Q}[H(S_T)].$

## Derivation

Integrating the SDE gives

$S_T=S_0\exp((r-q-\tfrac12\sigma^2)T+\sigma\sqrt{T}Z),\quad Z\sim N(0,1).$

Substituting this random variable into $H$ and integrating against the normal
density produces the price. The BSM formula is the closed-form evaluation for
$H=(S_T-K)^+$ or $(K-S_T)^+$.

## Worked numbers

With $S_0=100$, $r=0.05$, $q=0$, $\sigma=0.2$, $T=1$, the expected terminal
spot is $100e^{0.05}=105.1271096$. Discounting gives
$e^{-0.05}(105.1271096)=100$, as required by the martingale property of the
discounted stock. This checks the drift and discounting arithmetic separately
from the option integral.

## Pitfalls and code bridge

The pricing measure is not the physical forecasting measure. Replacing $r-q$
with an estimated historical drift changes the model. Use
`black_scholes_price` and compare the risk-neutral parity in the notebook.

## Beginner bridge for 6.4 Risk-neutral expectation and the heat equation

The lesson on 6 4 risk neutral expectation and the heat equation asks which observable or state variable is being measured.
For 6 4 risk neutral expectation and the heat equation, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 4 risk neutral expectation and the heat equation should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 4 risk neutral expectation and the heat equation] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 4 risk neutral expectation and the heat equation, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 4 risk neutral expectation and the heat equation connected to the research question.

### Numerical bridge

For 6 4 risk neutral expectation and the heat equation, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for 6 4 risk neutral expectation and the heat equation is one unit, while the relative change is $1/10=0.1000$.
For 6 4 risk neutral expectation and the heat equation, this distinction matters whenever scale or units affect interpretation.

For 6 4 risk neutral expectation and the heat equation, the hand calculation is

$$

\Delta x=(11)-10=1.

$$

For 6 4 risk neutral expectation and the heat equation, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 4 risk neutral expectation and the heat equation is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 4 risk neutral expectation and the heat equation, record the sampling frequency and timezone before calculating.
For 6 4 risk neutral expectation and the heat equation, record whether observations are synthetic, historical, or live.
For 6 4 risk neutral expectation and the heat equation, state whether parameters are known, estimated, or calibrated.
For 6 4 risk neutral expectation and the heat equation, state which data were available at the decision timestamp.
For 6 4 risk neutral expectation and the heat equation, declare the currency, unit scale, and annualization convention.
For 6 4 risk neutral expectation and the heat equation, distinguish a conditional model statement from an empirical claim.
For 6 4 risk neutral expectation and the heat equation, write the boundary case that should be true at zero exposure.
For 6 4 risk neutral expectation and the heat equation, write the perturbation whose direction has a known interpretation.
For 6 4 risk neutral expectation and the heat equation, store the configuration and random seed when randomness is used.
For 6 4 risk neutral expectation and the heat equation, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 4 risk neutral expectation and the heat equation | Failure signal | 6 4 risk neutral expectation and the heat equation |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 4 risk neutral expectation and the heat equation |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 4 risk neutral expectation and the heat equation |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 4 risk neutral expectation and the heat equation |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 4 risk neutral expectation and the heat equation |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 4 risk neutral expectation and the heat equation |

### Implementation bridge

For 6 4 risk neutral expectation and the heat equation, connect the equation to the matching function under `src/quantxyz/`.
For 6 4 risk neutral expectation and the heat equation, test one analytical value and one invalid input. For 6 4 risk neutral expectation and the heat equation, compare
the library output with an independently written reference, not a copied expression.
For 6 4 risk neutral expectation and the heat equation, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 4 risk neutral expectation and the heat equation, a plausible result can still fail because the sample was revised after
the decision time. For 6 4 risk neutral expectation and the heat equation, dependence can invalidate an independent-error
formula. For 6 4 risk neutral expectation and the heat equation, omitted fees or constraints can reverse an economic conclusion.
For 6 4 risk neutral expectation and the heat equation, a calibrated parameter can fit the sample while failing out of sample.
For 6 4 risk neutral expectation and the heat equation, synthetic data can verify a code path but cannot prove a market edge.
For 6 4 risk neutral expectation and the heat equation, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 4 risk neutral expectation and the heat equation, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 4 risk neutral expectation and the heat equation, recompute the example after increasing the reference input by 10%.
For 6 4 risk neutral expectation and the heat equation, explain whether the absolute and relative conclusions agree. For
6 4 risk neutral expectation and the heat equation, add a test for the zero-input boundary and one test for a non-finite value.
For 6 4 risk neutral expectation and the heat equation, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.4 Risk-neutral expectation and the heat equation

For 6 4 risk neutral expectation and the heat equation, calculate the output with the reference input and write the unit beside the result.
For 6 4 risk neutral expectation and the heat equation, repeat the calculation after increasing the first input by one percent.
For 6 4 risk neutral expectation and the heat equation, compare the absolute response with the response measured in relative units.
For 6 4 risk neutral expectation and the heat equation, identify the parameter that controls scale and the parameter that controls direction.
For 6 4 risk neutral expectation and the heat equation, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 4 risk neutral expectation and the heat equation, verify that the data timestamp precedes the decision timestamp.
For 6 4 risk neutral expectation and the heat equation, test a zero-exposure case and record the expected limiting value.
For 6 4 risk neutral expectation and the heat equation, test a negative or invalid input and require an explicit failure.
For 6 4 risk neutral expectation and the heat equation, inspect whether rounding changes the sign of the final quantity.
For 6 4 risk neutral expectation and the heat equation, preserve the unrounded intermediate value in the notebook output.
For 6 4 risk neutral expectation and the heat equation, compare the implementation with a second independently written calculation.
For 6 4 risk neutral expectation and the heat equation, report the tolerance before comparing floating-point values.
For 6 4 risk neutral expectation and the heat equation, record the random seed only when a random draw is actually used.
For 6 4 risk neutral expectation and the heat equation, document the sample frequency and timezone in the experiment metadata.
For 6 4 risk neutral expectation and the heat equation, distinguish a model assumption from a fact observed in data.
For 6 4 risk neutral expectation and the heat equation, explain which failure mode would make the formula economically misleading.
For 6 4 risk neutral expectation and the heat equation, add a sensitivity row for a small positive perturbation.
For 6 4 risk neutral expectation and the heat equation, add a sensitivity row for a small negative perturbation.
For 6 4 risk neutral expectation and the heat equation, verify that units remain consistent after annualization or rescaling.
For 6 4 risk neutral expectation and the heat equation, state whether dependence between observations changes the uncertainty calculation.
For 6 4 risk neutral expectation and the heat equation, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 4 risk neutral expectation and the heat equation, identify a possible survivorship path and the universe check that blocks it.
For 6 4 risk neutral expectation and the heat equation, state what synthetic data can test and what it cannot establish.
For 6 4 risk neutral expectation and the heat equation, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 4 risk neutral expectation and the heat equation, write one unit test for a known analytical value.
For 6 4 risk neutral expectation and the heat equation, write one invariant test for a boundary or conservation relationship.
For 6 4 risk neutral expectation and the heat equation, write one negative test for malformed input.
For 6 4 risk neutral expectation and the heat equation, store the configuration hash beside the output artifact.
For 6 4 risk neutral expectation and the heat equation, reproduce the calculation from a clean checkout before interpreting it.
For 6 4 risk neutral expectation and the heat equation, finish by stating the evidence threshold required for a stronger claim.
