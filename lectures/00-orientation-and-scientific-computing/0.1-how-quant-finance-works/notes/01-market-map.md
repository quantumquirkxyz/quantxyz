# 0.1 Market map: what a quant actually measures

## Intuition

A quant converts an economic question into an observable payoff, a data set,
an estimator, and a decision rule. Pricing asks for a present value; research
asks whether a conditional expectation differs from a benchmark; risk asks how
bad the distribution can become. These are different questions.

## Definition and derivation

For a position with future cash flow $X_T$, a deterministic continuously
compounded discount rate $r$, and maturity $T$, the no-arbitrage value under
the modelling assumptions is

$$V_0=e^{-rT}X_T.$$

If $X_T$ is random, a risk-neutral model instead uses

$$V_0=e^{-rT}\mathbb{E}^{\mathbb{Q}}[X_T].$$

The measure $\mathbb{Q}$ is a pricing device, not a claim that investors have
risk-neutral preferences. A statistical forecast under the physical measure
$\mathbb{P}$ answers a different question.

## Complete worked numbers

Suppose a one-year payoff is $110$, $r=0.05$, and the model is deterministic.
Then $e^{-0.05}=0.9512294245$, so

$$V_0=0.9512294245\times110=104.6356367.$$

Changing the question to a 50/50 payoff of $80$ or $140$ gives an expected
payoff of $(80+140)/2=110$ only under equal probabilities; it does not make
the payoff riskless.

## Python parity check

```python
from math import exp

assert abs(exp(-0.05) * 110.0 - 104.6356367) < 1e-7
```

## Limitations

The calculation omits credit risk, funding, taxes, liquidity, and model error.
The next notes turn the market map into numerical research practice.

## Beginner bridge for 0.1 Market map: what a quant actually measures

The lesson on 0 1 market map what a quant actually measures asks which observable or state variable is being measured.
For 0 1 market map what a quant actually measures, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 0 1 market map what a quant actually measures should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 0 1 market map what a quant actually measures] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 0 1 market map what a quant actually measures, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 0 1 market map what a quant actually measures connected to the research question.

### Numerical bridge

For 0 1 market map what a quant actually measures, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 0 1 market map what a quant actually measures is one unit, while the relative change is $1/4=0.2500$.
For 0 1 market map what a quant actually measures, this distinction matters whenever scale or units affect interpretation.

For 0 1 market map what a quant actually measures, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For 0 1 market map what a quant actually measures, the limiting case is obtained by setting the perturbation to zero.
The expected output for 0 1 market map what a quant actually measures is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 0 1 market map what a quant actually measures, record the sampling frequency and timezone before calculating.
For 0 1 market map what a quant actually measures, record whether observations are synthetic, historical, or live.
For 0 1 market map what a quant actually measures, state whether parameters are known, estimated, or calibrated.
For 0 1 market map what a quant actually measures, state which data were available at the decision timestamp.
For 0 1 market map what a quant actually measures, declare the currency, unit scale, and annualization convention.
For 0 1 market map what a quant actually measures, distinguish a conditional model statement from an empirical claim.
For 0 1 market map what a quant actually measures, write the boundary case that should be true at zero exposure.
For 0 1 market map what a quant actually measures, write the perturbation whose direction has a known interpretation.
For 0 1 market map what a quant actually measures, store the configuration and random seed when randomness is used.
For 0 1 market map what a quant actually measures, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 0 1 market map what a quant actually measures | Failure signal | 0 1 market map what a quant actually measures |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 0 1 market map what a quant actually measures |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 0 1 market map what a quant actually measures |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 0 1 market map what a quant actually measures |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 0 1 market map what a quant actually measures |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 0 1 market map what a quant actually measures |

### Implementation bridge

For 0 1 market map what a quant actually measures, connect the equation to the matching function under `src/quantxyz/`.
For 0 1 market map what a quant actually measures, test one analytical value and one invalid input. For 0 1 market map what a quant actually measures, compare
the library output with an independently written reference, not a copied expression.
For 0 1 market map what a quant actually measures, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 0 1 market map what a quant actually measures, a plausible result can still fail because the sample was revised after
the decision time. For 0 1 market map what a quant actually measures, dependence can invalidate an independent-error
formula. For 0 1 market map what a quant actually measures, omitted fees or constraints can reverse an economic conclusion.
For 0 1 market map what a quant actually measures, a calibrated parameter can fit the sample while failing out of sample.
For 0 1 market map what a quant actually measures, synthetic data can verify a code path but cannot prove a market edge.
For 0 1 market map what a quant actually measures, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 0 1 market map what a quant actually measures, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 0 1 market map what a quant actually measures, recompute the example after increasing the reference input by 10%.
For 0 1 market map what a quant actually measures, explain whether the absolute and relative conclusions agree. For
0 1 market map what a quant actually measures, add a test for the zero-input boundary and one test for a non-finite value.
For 0 1 market map what a quant actually measures, finish with one sentence describing what this note does not prove.

## Additional worked checks for 0.1 Market map: what a quant actually measures

For 0 1 market map what a quant actually measures, calculate the output with the reference input and write the unit beside the result.
For 0 1 market map what a quant actually measures, repeat the calculation after increasing the first input by one percent.
For 0 1 market map what a quant actually measures, compare the absolute response with the response measured in relative units.
For 0 1 market map what a quant actually measures, identify the parameter that controls scale and the parameter that controls direction.
For 0 1 market map what a quant actually measures, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 0 1 market map what a quant actually measures, verify that the data timestamp precedes the decision timestamp.
For 0 1 market map what a quant actually measures, test a zero-exposure case and record the expected limiting value.
For 0 1 market map what a quant actually measures, test a negative or invalid input and require an explicit failure.
For 0 1 market map what a quant actually measures, inspect whether rounding changes the sign of the final quantity.
For 0 1 market map what a quant actually measures, preserve the unrounded intermediate value in the notebook output.
For 0 1 market map what a quant actually measures, compare the implementation with a second independently written calculation.
For 0 1 market map what a quant actually measures, report the tolerance before comparing floating-point values.
For 0 1 market map what a quant actually measures, record the random seed only when a random draw is actually used.
For 0 1 market map what a quant actually measures, document the sample frequency and timezone in the experiment metadata.
For 0 1 market map what a quant actually measures, distinguish a model assumption from a fact observed in data.
For 0 1 market map what a quant actually measures, explain which failure mode would make the formula economically misleading.
For 0 1 market map what a quant actually measures, add a sensitivity row for a small positive perturbation.
For 0 1 market map what a quant actually measures, add a sensitivity row for a small negative perturbation.
For 0 1 market map what a quant actually measures, verify that units remain consistent after annualization or rescaling.
For 0 1 market map what a quant actually measures, state whether dependence between observations changes the uncertainty calculation.
For 0 1 market map what a quant actually measures, identify a possible look-ahead path and the timestamp check that blocks it.
For 0 1 market map what a quant actually measures, identify a possible survivorship path and the universe check that blocks it.
For 0 1 market map what a quant actually measures, state what synthetic data can test and what it cannot establish.
For 0 1 market map what a quant actually measures, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 0 1 market map what a quant actually measures, write one unit test for a known analytical value.
For 0 1 market map what a quant actually measures, write one invariant test for a boundary or conservation relationship.
For 0 1 market map what a quant actually measures, write one negative test for malformed input.
For 0 1 market map what a quant actually measures, store the configuration hash beside the output artifact.
For 0 1 market map what a quant actually measures, reproduce the calculation from a clean checkout before interpreting it.
For 0 1 market map what a quant actually measures, finish by stating the evidence threshold required for a stronger claim.
