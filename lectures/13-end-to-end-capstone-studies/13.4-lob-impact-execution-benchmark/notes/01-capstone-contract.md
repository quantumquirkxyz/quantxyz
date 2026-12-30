# 13.4 Capstone contract: synthetic limit-order-book execution

## Intuition and definition

Execution research compares a schedule against a benchmark while accounting for
spread, fees, and impact. Implementation shortfall is

$$IS=\text{actual cost}-\text{decision price cost}.$$

For a buy order of $q$ units, decision price $p_0$, and fills $(q_i,p_i)$,
$IS=\sum_iq_ip_i-qp_0+\text{fees}$.

## Complete numbers

Buy $q=10$ at decision price $100$. Fill five at $100.10$ and five at
$100.30$; actual cost is $5(100.10)+5(100.30)=1002$. Decision cost is
$10(100)=1000$. With a fee of $0.50$, $IS=1002-1000+0.50=2.50$.

## Python parity check

```python
actual = 5 * 100.10 + 5 * 100.30
shortfall = actual - 10 * 100.0 + 0.50
assert abs(shortfall - 2.50) < 1e-12
```

## Limitations

Synthetic books do not reproduce queue position, cancellations, latency, or
adversarial order flow. The benchmark must expose these assumptions.

## Beginner bridge for 13.4 Capstone contract: synthetic limit-order-book execution

The lesson on 13 4 capstone contract synthetic limit order book execution asks which observable or state variable is being measured.
For 13 4 capstone contract synthetic limit order book execution, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 13 4 capstone contract synthetic limit order book execution should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 13 4 capstone contract synthetic limit order book execution] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 13 4 capstone contract synthetic limit order book execution, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 13 4 capstone contract synthetic limit order book execution connected to the research question.

### Numerical bridge

For 13 4 capstone contract synthetic limit order book execution, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for 13 4 capstone contract synthetic limit order book execution is one unit, while the relative change is $1/3=0.3333$.
For 13 4 capstone contract synthetic limit order book execution, this distinction matters whenever scale or units affect interpretation.

For 13 4 capstone contract synthetic limit order book execution, the hand calculation is

$$
\Delta x=(4)-3=1.
$$

For 13 4 capstone contract synthetic limit order book execution, the limiting case is obtained by setting the perturbation to zero.
The expected output for 13 4 capstone contract synthetic limit order book execution is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 13 4 capstone contract synthetic limit order book execution, record the sampling frequency and timezone before calculating.
For 13 4 capstone contract synthetic limit order book execution, record whether observations are synthetic, historical, or live.
For 13 4 capstone contract synthetic limit order book execution, state whether parameters are known, estimated, or calibrated.
For 13 4 capstone contract synthetic limit order book execution, state which data were available at the decision timestamp.
For 13 4 capstone contract synthetic limit order book execution, declare the currency, unit scale, and annualization convention.
For 13 4 capstone contract synthetic limit order book execution, distinguish a conditional model statement from an empirical claim.
For 13 4 capstone contract synthetic limit order book execution, write the boundary case that should be true at zero exposure.
For 13 4 capstone contract synthetic limit order book execution, write the perturbation whose direction has a known interpretation.
For 13 4 capstone contract synthetic limit order book execution, store the configuration and random seed when randomness is used.
For 13 4 capstone contract synthetic limit order book execution, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 13 4 capstone contract synthetic limit order book execution | Failure signal | 13 4 capstone contract synthetic limit order book execution |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 13 4 capstone contract synthetic limit order book execution |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 13 4 capstone contract synthetic limit order book execution |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 13 4 capstone contract synthetic limit order book execution |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 13 4 capstone contract synthetic limit order book execution |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 13 4 capstone contract synthetic limit order book execution |

### Implementation bridge

For 13 4 capstone contract synthetic limit order book execution, connect the equation to the matching function under `src/quantxyz/`.
For 13 4 capstone contract synthetic limit order book execution, test one analytical value and one invalid input. For 13 4 capstone contract synthetic limit order book execution, compare
the library output with an independently written reference, not a copied expression.
For 13 4 capstone contract synthetic limit order book execution, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 13 4 capstone contract synthetic limit order book execution, a plausible result can still fail because the sample was revised after
the decision time. For 13 4 capstone contract synthetic limit order book execution, dependence can invalidate an independent-error
formula. For 13 4 capstone contract synthetic limit order book execution, omitted fees or constraints can reverse an economic conclusion.
For 13 4 capstone contract synthetic limit order book execution, a calibrated parameter can fit the sample while failing out of sample.
For 13 4 capstone contract synthetic limit order book execution, synthetic data can verify a code path but cannot prove a market edge.
For 13 4 capstone contract synthetic limit order book execution, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 13 4 capstone contract synthetic limit order book execution, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 13 4 capstone contract synthetic limit order book execution, recompute the example after increasing the reference input by 10%.
For 13 4 capstone contract synthetic limit order book execution, explain whether the absolute and relative conclusions agree. For
13 4 capstone contract synthetic limit order book execution, add a test for the zero-input boundary and one test for a non-finite value.
For 13 4 capstone contract synthetic limit order book execution, finish with one sentence describing what this note does not prove.

## Additional worked checks for 13.4 Capstone contract: synthetic limit-order-book execution

For 13 4 capstone contract synthetic limit order book execution, calculate the output with the reference input and write the unit beside the result.
For 13 4 capstone contract synthetic limit order book execution, repeat the calculation after increasing the first input by one percent.
For 13 4 capstone contract synthetic limit order book execution, compare the absolute response with the response measured in relative units.
For 13 4 capstone contract synthetic limit order book execution, identify the parameter that controls scale and the parameter that controls direction.
For 13 4 capstone contract synthetic limit order book execution, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 13 4 capstone contract synthetic limit order book execution, verify that the data timestamp precedes the decision timestamp.
For 13 4 capstone contract synthetic limit order book execution, test a zero-exposure case and record the expected limiting value.
For 13 4 capstone contract synthetic limit order book execution, test a negative or invalid input and require an explicit failure.
For 13 4 capstone contract synthetic limit order book execution, inspect whether rounding changes the sign of the final quantity.
For 13 4 capstone contract synthetic limit order book execution, preserve the unrounded intermediate value in the notebook output.
For 13 4 capstone contract synthetic limit order book execution, compare the implementation with a second independently written calculation.
For 13 4 capstone contract synthetic limit order book execution, report the tolerance before comparing floating-point values.
For 13 4 capstone contract synthetic limit order book execution, record the random seed only when a random draw is actually used.
For 13 4 capstone contract synthetic limit order book execution, document the sample frequency and timezone in the experiment metadata.
For 13 4 capstone contract synthetic limit order book execution, distinguish a model assumption from a fact observed in data.
For 13 4 capstone contract synthetic limit order book execution, explain which failure mode would make the formula economically misleading.
For 13 4 capstone contract synthetic limit order book execution, add a sensitivity row for a small positive perturbation.
For 13 4 capstone contract synthetic limit order book execution, add a sensitivity row for a small negative perturbation.
For 13 4 capstone contract synthetic limit order book execution, verify that units remain consistent after annualization or rescaling.
For 13 4 capstone contract synthetic limit order book execution, state whether dependence between observations changes the uncertainty calculation.
For 13 4 capstone contract synthetic limit order book execution, identify a possible look-ahead path and the timestamp check that blocks it.
For 13 4 capstone contract synthetic limit order book execution, identify a possible survivorship path and the universe check that blocks it.
For 13 4 capstone contract synthetic limit order book execution, state what synthetic data can test and what it cannot establish.
For 13 4 capstone contract synthetic limit order book execution, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 13 4 capstone contract synthetic limit order book execution, write one unit test for a known analytical value.
For 13 4 capstone contract synthetic limit order book execution, write one invariant test for a boundary or conservation relationship.
For 13 4 capstone contract synthetic limit order book execution, write one negative test for malformed input.
For 13 4 capstone contract synthetic limit order book execution, store the configuration hash beside the output artifact.
For 13 4 capstone contract synthetic limit order book execution, reproduce the calculation from a clean checkout before interpreting it.
For 13 4 capstone contract synthetic limit order book execution, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 13.4 Capstone contract: synthetic limit-order-book execution

1. For 13 4 capstone contract synthetic limit order book execution, define the target before looking at any computed output.
2. For 13 4 capstone contract synthetic limit order book execution, write the input vector and preserve its ordering.
3. For 13 4 capstone contract synthetic limit order book execution, record whether each quantity is a level, return, rate, price, or probability.
4. For 13 4 capstone contract synthetic limit order book execution, state the time unit and the endpoint convention.
5. For 13 4 capstone contract synthetic limit order book execution, separate deterministic arithmetic from random sampling.
6. For 13 4 capstone contract synthetic limit order book execution, use a reference value that can be computed by hand.
7. For 13 4 capstone contract synthetic limit order book execution, calculate the numerator before calculating the denominator.
8. For 13 4 capstone contract synthetic limit order book execution, check the denominator is finite and non-zero.
9. For 13 4 capstone contract synthetic limit order book execution, retain sufficient precision for the final comparison.
