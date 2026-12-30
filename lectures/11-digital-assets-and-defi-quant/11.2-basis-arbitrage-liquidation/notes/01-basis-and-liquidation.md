# 11.2 Basis, cash-and-carry, and liquidation arithmetic

## Definition

Simple annualized basis for spot $S$, futures price $F$, and days $d$ is

$$b=\left(\frac{F}{S}-1\right)\frac{365}{d}.$$

For isolated leverage $L$ and maintenance margin $m$, a simplified long
liquidation estimate is $P_{liq}=P_0[1-(1/L-m)]$.

## Complete numbers

With $S=100$, $F=101$, $d=30$,
$b=(101/100-1)(365/30)=0.1216667$, or $12.16667\%$ annualized.

With $P_0=100$, $L=5$, $m=0.05$, the allowable adverse move is
$1/5-0.05=0.15$, so $P_{liq}=100(1-0.15)=85$.

## Python parity check

```python
from quantxyz.crypto.perpetuals import annualized_basis
from quantxyz.crypto.liquidation import liquidation_price

assert abs(annualized_basis(100.0, 101.0, 30.0) - 0.1216666667) < 1e-9
assert liquidation_price(100.0, 5.0, 0.05) == 85.0
```

## Limitations

Real liquidation engines include fees, maintenance tiers, mark prices, partial
liquidation, insurance funds, and cross-margin offsets.

## Applied derivation for basis and liquidation

The governing quantity is (F/S-1)365/d; the scope is carry, margin, and liquidation. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.2-basis-arbitrage-liquidation].

The audit below records the model boundary before arithmetic [lesson 11.2-basis-arbitrage-liquidation]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.2-basis-arbitrage-liquidation`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.2-basis-arbitrage-liquidation`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.2-basis-arbitrage-liquidation`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.2-basis-arbitrage-liquidation`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.2-basis-arbitrage-liquidation`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.2-basis-arbitrage-liquidation`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.2-basis-arbitrage-liquidation`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.2-basis-arbitrage-liquidation`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.2-basis-arbitrage-liquidation`).

## Beginner bridge for 11.2 Basis, cash-and-carry, and liquidation arithmetic

The lesson on 11 2 basis cash and carry and liquidation arithmetic asks which observable or state variable is being measured.
For 11 2 basis cash and carry and liquidation arithmetic, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 11 2 basis cash and carry and liquidation arithmetic should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 11 2 basis cash and carry and liquidation arithmetic] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 11 2 basis cash and carry and liquidation arithmetic, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 11 2 basis cash and carry and liquidation arithmetic connected to the research question.

### Numerical bridge

For 11 2 basis cash and carry and liquidation arithmetic, use a reference input of 2 units and a perturbed input of 3 units.
The absolute change for 11 2 basis cash and carry and liquidation arithmetic is one unit, while the relative change is $1/2=0.5000$.
For 11 2 basis cash and carry and liquidation arithmetic, this distinction matters whenever scale or units affect interpretation.

For 11 2 basis cash and carry and liquidation arithmetic, the hand calculation is

$$
\Delta x=(3)-2=1.
$$

For 11 2 basis cash and carry and liquidation arithmetic, the limiting case is obtained by setting the perturbation to zero.
The expected output for 11 2 basis cash and carry and liquidation arithmetic is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 11 2 basis cash and carry and liquidation arithmetic, record the sampling frequency and timezone before calculating.
For 11 2 basis cash and carry and liquidation arithmetic, record whether observations are synthetic, historical, or live.
For 11 2 basis cash and carry and liquidation arithmetic, state whether parameters are known, estimated, or calibrated.
For 11 2 basis cash and carry and liquidation arithmetic, state which data were available at the decision timestamp.
For 11 2 basis cash and carry and liquidation arithmetic, declare the currency, unit scale, and annualization convention.
For 11 2 basis cash and carry and liquidation arithmetic, distinguish a conditional model statement from an empirical claim.
For 11 2 basis cash and carry and liquidation arithmetic, write the boundary case that should be true at zero exposure.
For 11 2 basis cash and carry and liquidation arithmetic, write the perturbation whose direction has a known interpretation.
For 11 2 basis cash and carry and liquidation arithmetic, store the configuration and random seed when randomness is used.
For 11 2 basis cash and carry and liquidation arithmetic, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 11 2 basis cash and carry and liquidation arithmetic | Failure signal | 11 2 basis cash and carry and liquidation arithmetic |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 11 2 basis cash and carry and liquidation arithmetic |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 11 2 basis cash and carry and liquidation arithmetic |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 11 2 basis cash and carry and liquidation arithmetic |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 11 2 basis cash and carry and liquidation arithmetic |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 11 2 basis cash and carry and liquidation arithmetic |

### Implementation bridge

For 11 2 basis cash and carry and liquidation arithmetic, connect the equation to the matching function under `src/quantxyz/`.
For 11 2 basis cash and carry and liquidation arithmetic, test one analytical value and one invalid input. For 11 2 basis cash and carry and liquidation arithmetic, compare
the library output with an independently written reference, not a copied expression.
For 11 2 basis cash and carry and liquidation arithmetic, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 11 2 basis cash and carry and liquidation arithmetic, a plausible result can still fail because the sample was revised after
the decision time. For 11 2 basis cash and carry and liquidation arithmetic, dependence can invalidate an independent-error
formula. For 11 2 basis cash and carry and liquidation arithmetic, omitted fees or constraints can reverse an economic conclusion.
For 11 2 basis cash and carry and liquidation arithmetic, a calibrated parameter can fit the sample while failing out of sample.
For 11 2 basis cash and carry and liquidation arithmetic, synthetic data can verify a code path but cannot prove a market edge.
For 11 2 basis cash and carry and liquidation arithmetic, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 11 2 basis cash and carry and liquidation arithmetic, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 11 2 basis cash and carry and liquidation arithmetic, recompute the example after increasing the reference input by 10%.
For 11 2 basis cash and carry and liquidation arithmetic, explain whether the absolute and relative conclusions agree. For
11 2 basis cash and carry and liquidation arithmetic, add a test for the zero-input boundary and one test for a non-finite value.
For 11 2 basis cash and carry and liquidation arithmetic, finish with one sentence describing what this note does not prove.

## Additional worked checks for 11.2 Basis, cash-and-carry, and liquidation arithmetic

For 11 2 basis cash and carry and liquidation arithmetic, calculate the output with the reference input and write the unit beside the result.
For 11 2 basis cash and carry and liquidation arithmetic, repeat the calculation after increasing the first input by one percent.
For 11 2 basis cash and carry and liquidation arithmetic, compare the absolute response with the response measured in relative units.
For 11 2 basis cash and carry and liquidation arithmetic, identify the parameter that controls scale and the parameter that controls direction.
For 11 2 basis cash and carry and liquidation arithmetic, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 11 2 basis cash and carry and liquidation arithmetic, verify that the data timestamp precedes the decision timestamp.
For 11 2 basis cash and carry and liquidation arithmetic, test a zero-exposure case and record the expected limiting value.
For 11 2 basis cash and carry and liquidation arithmetic, test a negative or invalid input and require an explicit failure.
For 11 2 basis cash and carry and liquidation arithmetic, inspect whether rounding changes the sign of the final quantity.
For 11 2 basis cash and carry and liquidation arithmetic, preserve the unrounded intermediate value in the notebook output.
For 11 2 basis cash and carry and liquidation arithmetic, compare the implementation with a second independently written calculation.
For 11 2 basis cash and carry and liquidation arithmetic, report the tolerance before comparing floating-point values.
For 11 2 basis cash and carry and liquidation arithmetic, record the random seed only when a random draw is actually used.
For 11 2 basis cash and carry and liquidation arithmetic, document the sample frequency and timezone in the experiment metadata.
For 11 2 basis cash and carry and liquidation arithmetic, distinguish a model assumption from a fact observed in data.
For 11 2 basis cash and carry and liquidation arithmetic, explain which failure mode would make the formula economically misleading.
For 11 2 basis cash and carry and liquidation arithmetic, add a sensitivity row for a small positive perturbation.
For 11 2 basis cash and carry and liquidation arithmetic, add a sensitivity row for a small negative perturbation.
For 11 2 basis cash and carry and liquidation arithmetic, verify that units remain consistent after annualization or rescaling.
For 11 2 basis cash and carry and liquidation arithmetic, state whether dependence between observations changes the uncertainty calculation.
For 11 2 basis cash and carry and liquidation arithmetic, identify a possible look-ahead path and the timestamp check that blocks it.
For 11 2 basis cash and carry and liquidation arithmetic, identify a possible survivorship path and the universe check that blocks it.
For 11 2 basis cash and carry and liquidation arithmetic, state what synthetic data can test and what it cannot establish.
For 11 2 basis cash and carry and liquidation arithmetic, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 11 2 basis cash and carry and liquidation arithmetic, write one unit test for a known analytical value.
For 11 2 basis cash and carry and liquidation arithmetic, write one invariant test for a boundary or conservation relationship.
For 11 2 basis cash and carry and liquidation arithmetic, write one negative test for malformed input.
For 11 2 basis cash and carry and liquidation arithmetic, store the configuration hash beside the output artifact.
For 11 2 basis cash and carry and liquidation arithmetic, reproduce the calculation from a clean checkout before interpreting it.
For 11 2 basis cash and carry and liquidation arithmetic, finish by stating the evidence threshold required for a stronger claim.
