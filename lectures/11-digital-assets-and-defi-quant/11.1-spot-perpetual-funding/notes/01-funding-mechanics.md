# 11.1 Spot, perpetuals, and funding

## Intuition and definition

A perpetual future has no maturity date, so an exchange uses periodic funding
to keep its mark price near spot. If the funding rate is positive, longs pay
shorts. For notional $N$ and rate $f$, a long's cash flow is $-Nf$.

## Complete numbers

For $N=10{,}000$ and $f=0.0004$, the long pays
$10{,}000\times0.0004=4$ quote units during the interval. A short receives
$+4$. This is cash flow, not a guaranteed trading profit: fees, price changes,
margin, and funding-rate changes remain.

## Python parity check

```python
from quantxyz.crypto.perpetuals import funding_cash_flow

assert funding_cash_flow(10_000.0, 0.0004, long=True) == -4.0
assert funding_cash_flow(10_000.0, 0.0004, long=False) == 4.0
```

## Limitations

Venue formulas differ: some use mark/index premiums, caps, and interest
components. Read the venue specification before using this abstraction.

## Applied derivation for perpetual funding

The governing quantity is N f; the scope is mark, index, and cash flow. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.1-spot-perpetual-funding].

The audit below records the model boundary before arithmetic [lesson 11.1-spot-perpetual-funding]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.1-spot-perpetual-funding`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.1-spot-perpetual-funding`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.1-spot-perpetual-funding`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.1-spot-perpetual-funding`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.1-spot-perpetual-funding`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.1-spot-perpetual-funding`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.1-spot-perpetual-funding`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.1-spot-perpetual-funding`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.1-spot-perpetual-funding`).

## Beginner bridge for 11.1 Spot, perpetuals, and funding

The lesson on 11 1 spot perpetuals and funding asks which observable or state variable is being measured.
For 11 1 spot perpetuals and funding, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 11 1 spot perpetuals and funding should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 11 1 spot perpetuals and funding] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 11 1 spot perpetuals and funding, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 11 1 spot perpetuals and funding connected to the research question.

### Numerical bridge

For 11 1 spot perpetuals and funding, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for 11 1 spot perpetuals and funding is one unit, while the relative change is $1/3=0.3333$.
For 11 1 spot perpetuals and funding, this distinction matters whenever scale or units affect interpretation.

For 11 1 spot perpetuals and funding, the hand calculation is

$$
\Delta x=(4)-3=1.
$$

For 11 1 spot perpetuals and funding, the limiting case is obtained by setting the perturbation to zero.
The expected output for 11 1 spot perpetuals and funding is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 11 1 spot perpetuals and funding, record the sampling frequency and timezone before calculating.
For 11 1 spot perpetuals and funding, record whether observations are synthetic, historical, or live.
For 11 1 spot perpetuals and funding, state whether parameters are known, estimated, or calibrated.
For 11 1 spot perpetuals and funding, state which data were available at the decision timestamp.
For 11 1 spot perpetuals and funding, declare the currency, unit scale, and annualization convention.
For 11 1 spot perpetuals and funding, distinguish a conditional model statement from an empirical claim.
For 11 1 spot perpetuals and funding, write the boundary case that should be true at zero exposure.
For 11 1 spot perpetuals and funding, write the perturbation whose direction has a known interpretation.
For 11 1 spot perpetuals and funding, store the configuration and random seed when randomness is used.
For 11 1 spot perpetuals and funding, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 11 1 spot perpetuals and funding | Failure signal | 11 1 spot perpetuals and funding |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 11 1 spot perpetuals and funding |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 11 1 spot perpetuals and funding |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 11 1 spot perpetuals and funding |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 11 1 spot perpetuals and funding |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 11 1 spot perpetuals and funding |

### Implementation bridge

For 11 1 spot perpetuals and funding, connect the equation to the matching function under `src/quantxyz/`.
For 11 1 spot perpetuals and funding, test one analytical value and one invalid input. For 11 1 spot perpetuals and funding, compare
the library output with an independently written reference, not a copied expression.
For 11 1 spot perpetuals and funding, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 11 1 spot perpetuals and funding, a plausible result can still fail because the sample was revised after
the decision time. For 11 1 spot perpetuals and funding, dependence can invalidate an independent-error
formula. For 11 1 spot perpetuals and funding, omitted fees or constraints can reverse an economic conclusion.
For 11 1 spot perpetuals and funding, a calibrated parameter can fit the sample while failing out of sample.
For 11 1 spot perpetuals and funding, synthetic data can verify a code path but cannot prove a market edge.
For 11 1 spot perpetuals and funding, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 11 1 spot perpetuals and funding, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 11 1 spot perpetuals and funding, recompute the example after increasing the reference input by 10%.
For 11 1 spot perpetuals and funding, explain whether the absolute and relative conclusions agree. For
11 1 spot perpetuals and funding, add a test for the zero-input boundary and one test for a non-finite value.
For 11 1 spot perpetuals and funding, finish with one sentence describing what this note does not prove.

## Additional worked checks for 11.1 Spot, perpetuals, and funding

For 11 1 spot perpetuals and funding, calculate the output with the reference input and write the unit beside the result.
For 11 1 spot perpetuals and funding, repeat the calculation after increasing the first input by one percent.
For 11 1 spot perpetuals and funding, compare the absolute response with the response measured in relative units.
For 11 1 spot perpetuals and funding, identify the parameter that controls scale and the parameter that controls direction.
For 11 1 spot perpetuals and funding, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 11 1 spot perpetuals and funding, verify that the data timestamp precedes the decision timestamp.
For 11 1 spot perpetuals and funding, test a zero-exposure case and record the expected limiting value.
For 11 1 spot perpetuals and funding, test a negative or invalid input and require an explicit failure.
For 11 1 spot perpetuals and funding, inspect whether rounding changes the sign of the final quantity.
For 11 1 spot perpetuals and funding, preserve the unrounded intermediate value in the notebook output.
For 11 1 spot perpetuals and funding, compare the implementation with a second independently written calculation.
For 11 1 spot perpetuals and funding, report the tolerance before comparing floating-point values.
For 11 1 spot perpetuals and funding, record the random seed only when a random draw is actually used.
For 11 1 spot perpetuals and funding, document the sample frequency and timezone in the experiment metadata.
For 11 1 spot perpetuals and funding, distinguish a model assumption from a fact observed in data.
For 11 1 spot perpetuals and funding, explain which failure mode would make the formula economically misleading.
For 11 1 spot perpetuals and funding, add a sensitivity row for a small positive perturbation.
For 11 1 spot perpetuals and funding, add a sensitivity row for a small negative perturbation.
For 11 1 spot perpetuals and funding, verify that units remain consistent after annualization or rescaling.
For 11 1 spot perpetuals and funding, state whether dependence between observations changes the uncertainty calculation.
For 11 1 spot perpetuals and funding, identify a possible look-ahead path and the timestamp check that blocks it.
For 11 1 spot perpetuals and funding, identify a possible survivorship path and the universe check that blocks it.
For 11 1 spot perpetuals and funding, state what synthetic data can test and what it cannot establish.
For 11 1 spot perpetuals and funding, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 11 1 spot perpetuals and funding, write one unit test for a known analytical value.
For 11 1 spot perpetuals and funding, write one invariant test for a boundary or conservation relationship.
For 11 1 spot perpetuals and funding, write one negative test for malformed input.
For 11 1 spot perpetuals and funding, store the configuration hash beside the output artifact.
For 11 1 spot perpetuals and funding, reproduce the calculation from a clean checkout before interpreting it.
For 11 1 spot perpetuals and funding, finish by stating the evidence threshold required for a stronger claim.
