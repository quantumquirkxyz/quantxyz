# 11.3 Constant-product AMMs: output and price impact

## Intuition and definition

An AMM with reserves $x,y$ preserves $xy=k$ after the fee-adjusted trade.
For effective input $\Delta x'=(1-\phi)\Delta x$,

$$\Delta y=\frac{y\Delta x'}{x+\Delta x'}.$$

## Complete numbers

Let $x=y=1{,}000$, input $\Delta x=100$, and fee $\phi=0.003$. The fee is
$0.3$, effective input is $99.7$, and output is

$$\Delta y=\frac{1000(99.7)}{1000+99.7}=90.661089.$$

The reserve-in after the trade is $1{,}100$ and reserve-out is
$909.338911$. Their product is approximately $1{,}000{,}272.8$, larger than
the pre-trade invariant because the fee stays in the pool.

## Python parity check

```python
from quantxyz.crypto.amm import constant_product_swap

result = constant_product_swap(1000.0, 1000.0, 100.0, 0.003)
assert abs(result.amount_out - 90.661089) < 1e-6
assert result.fee_paid == 0.3
```

## Limitations

This is a two-token, no-hook, no-concentrated-liquidity abstraction. Gas,
oracle risk, MEV, and reordering are not represented by the invariant.

## Applied derivation for constant-product AMM

The governing quantity is x y = k; the scope is invariant, fee, and price impact. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.3-constant-product-amms].

The audit below records the model boundary before arithmetic [lesson 11.3-constant-product-amms]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.3-constant-product-amms`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.3-constant-product-amms`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.3-constant-product-amms`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.3-constant-product-amms`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.3-constant-product-amms`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.3-constant-product-amms`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.3-constant-product-amms`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.3-constant-product-amms`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.3-constant-product-amms`).

## Beginner bridge for 11.3 Constant-product AMMs: output and price impact

The lesson on 11 3 constant product amms output and price impact asks which observable or state variable is being measured.
For 11 3 constant product amms output and price impact, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 11 3 constant product amms output and price impact should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 11 3 constant product amms output and price impact] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 11 3 constant product amms output and price impact, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 11 3 constant product amms output and price impact connected to the research question.

### Numerical bridge

For 11 3 constant product amms output and price impact, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for 11 3 constant product amms output and price impact is one unit, while the relative change is $1/10=0.1000$.
For 11 3 constant product amms output and price impact, this distinction matters whenever scale or units affect interpretation.

For 11 3 constant product amms output and price impact, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For 11 3 constant product amms output and price impact, the limiting case is obtained by setting the perturbation to zero.
The expected output for 11 3 constant product amms output and price impact is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 11 3 constant product amms output and price impact, record the sampling frequency and timezone before calculating.
For 11 3 constant product amms output and price impact, record whether observations are synthetic, historical, or live.
For 11 3 constant product amms output and price impact, state whether parameters are known, estimated, or calibrated.
For 11 3 constant product amms output and price impact, state which data were available at the decision timestamp.
For 11 3 constant product amms output and price impact, declare the currency, unit scale, and annualization convention.
For 11 3 constant product amms output and price impact, distinguish a conditional model statement from an empirical claim.
For 11 3 constant product amms output and price impact, write the boundary case that should be true at zero exposure.
For 11 3 constant product amms output and price impact, write the perturbation whose direction has a known interpretation.
For 11 3 constant product amms output and price impact, store the configuration and random seed when randomness is used.
For 11 3 constant product amms output and price impact, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 11 3 constant product amms output and price impact | Failure signal | 11 3 constant product amms output and price impact |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 11 3 constant product amms output and price impact |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 11 3 constant product amms output and price impact |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 11 3 constant product amms output and price impact |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 11 3 constant product amms output and price impact |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 11 3 constant product amms output and price impact |

### Implementation bridge

For 11 3 constant product amms output and price impact, connect the equation to the matching function under `src/quantxyz/`.
For 11 3 constant product amms output and price impact, test one analytical value and one invalid input. For 11 3 constant product amms output and price impact, compare
the library output with an independently written reference, not a copied expression.
For 11 3 constant product amms output and price impact, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 11 3 constant product amms output and price impact, a plausible result can still fail because the sample was revised after
the decision time. For 11 3 constant product amms output and price impact, dependence can invalidate an independent-error
formula. For 11 3 constant product amms output and price impact, omitted fees or constraints can reverse an economic conclusion.
For 11 3 constant product amms output and price impact, a calibrated parameter can fit the sample while failing out of sample.
For 11 3 constant product amms output and price impact, synthetic data can verify a code path but cannot prove a market edge.
For 11 3 constant product amms output and price impact, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 11 3 constant product amms output and price impact, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 11 3 constant product amms output and price impact, recompute the example after increasing the reference input by 10%.
For 11 3 constant product amms output and price impact, explain whether the absolute and relative conclusions agree. For
11 3 constant product amms output and price impact, add a test for the zero-input boundary and one test for a non-finite value.
For 11 3 constant product amms output and price impact, finish with one sentence describing what this note does not prove.

## Additional worked checks for 11.3 Constant-product AMMs: output and price impact

For 11 3 constant product amms output and price impact, calculate the output with the reference input and write the unit beside the result.
For 11 3 constant product amms output and price impact, repeat the calculation after increasing the first input by one percent.
For 11 3 constant product amms output and price impact, compare the absolute response with the response measured in relative units.
For 11 3 constant product amms output and price impact, identify the parameter that controls scale and the parameter that controls direction.
For 11 3 constant product amms output and price impact, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 11 3 constant product amms output and price impact, verify that the data timestamp precedes the decision timestamp.
For 11 3 constant product amms output and price impact, test a zero-exposure case and record the expected limiting value.
For 11 3 constant product amms output and price impact, test a negative or invalid input and require an explicit failure.
For 11 3 constant product amms output and price impact, inspect whether rounding changes the sign of the final quantity.
For 11 3 constant product amms output and price impact, preserve the unrounded intermediate value in the notebook output.
For 11 3 constant product amms output and price impact, compare the implementation with a second independently written calculation.
For 11 3 constant product amms output and price impact, report the tolerance before comparing floating-point values.
For 11 3 constant product amms output and price impact, record the random seed only when a random draw is actually used.
For 11 3 constant product amms output and price impact, document the sample frequency and timezone in the experiment metadata.
For 11 3 constant product amms output and price impact, distinguish a model assumption from a fact observed in data.
For 11 3 constant product amms output and price impact, explain which failure mode would make the formula economically misleading.
For 11 3 constant product amms output and price impact, add a sensitivity row for a small positive perturbation.
For 11 3 constant product amms output and price impact, add a sensitivity row for a small negative perturbation.
For 11 3 constant product amms output and price impact, verify that units remain consistent after annualization or rescaling.
For 11 3 constant product amms output and price impact, state whether dependence between observations changes the uncertainty calculation.
For 11 3 constant product amms output and price impact, identify a possible look-ahead path and the timestamp check that blocks it.
For 11 3 constant product amms output and price impact, identify a possible survivorship path and the universe check that blocks it.
For 11 3 constant product amms output and price impact, state what synthetic data can test and what it cannot establish.
For 11 3 constant product amms output and price impact, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 11 3 constant product amms output and price impact, write one unit test for a known analytical value.
For 11 3 constant product amms output and price impact, write one invariant test for a boundary or conservation relationship.
For 11 3 constant product amms output and price impact, write one negative test for malformed input.
For 11 3 constant product amms output and price impact, store the configuration hash beside the output artifact.
For 11 3 constant product amms output and price impact, reproduce the calculation from a clean checkout before interpreting it.
For 11 3 constant product amms output and price impact, finish by stating the evidence threshold required for a stronger claim.
