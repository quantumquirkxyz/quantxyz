# Markets and Market Microstructure — Theory Notes

## Assumptions

The examples use a deterministic finite limit-order book with price-time
ordering, non-negative displayed quantities, no hidden liquidity, and no
latency or cancellation race. They are mechanics exercises, not venue claims.

## Learning objectives

By the end, you should be able to define a limit-order book, calculate spread and imbalance, consume depth to compute VWAP, and explain why sequence gaps invalidate silent replay.

## 1. Quote mechanics

Let bid depth be Qb(p,t) and ask depth be Qa(p,t). The best prices are

$$b_t = max{p: Qb(p,t)>0}, \qquad a_t = min{p: Qa(p,t)>0}.$$

The midpoint, spread, and relative spread are

$$m_t=(a_t+b_t)/2, \qquad s_t=a_t-b_t, \qquad s_t/m_t.$$

For b=99 and a=101: m=100, s=2, and s/m=0.02=2%.

## 2. Imbalance and microprice

With best-level quantities qb and qa,

$$I_t=(q_b-q_a)/(q_b+q_a).$$

For qb=6 and qa=2, I=(6-2)/(6+2)=4/8=0.5.

A queue-weighted microprice is

$$\mu_t=(a_tq_b+b_tq_a)/(q_b+q_a).$$

With a=101, b=99, qb=6, qa=2:

$$\mu=(101\times6+99\times2)/8=804/8=100.5.$$

This is a descriptive statistic, not an executable quote or a return forecast.

## 3. Depth consumption and VWAP

For ask levels (pi,qi) and target quantity Q, consume

$$x_i=min(q_i,Q-\sum_{j<i}x_j).$$

Then

$$VWAP=\frac{\sum_i p_ix_i}{\sum_i x_i}.$$

For asks (101,2),(102,4) and Q=5:

x1=2, x2=3; cash=101(2)+102(3)=508; VWAP=508/5=101.6.

The best ask is 101, but the five-unit average is 101.6.

## 4. Snapshot and delta replay

A snapshot initializes all levels. A delta replaces a level quantity; quantity zero deletes it. Strict replay requires

$$sequence_k=sequence_{k-1}+1.$$

A duplicate is recorded and ignored. A gap triggers recovery from a new snapshot. Continuing silently after a gap produces an unknown state and can corrupt every downstream metric.

## 5. Execution interpretation

For a fully filled buy order,

$$IS=VWAP-m_0,$$

before fees and other costs. This depends on depth, order size, latency, queue position, venue rules, and data quality.

## Research boundary

Synthetic examples teach mechanics only. They do not establish a venue-specific impact law, predict returns, or demonstrate profitability.

## Exercises

1. Calculate spread, relative spread, imbalance, and microprice for b=49, a=51, qb=3, qa=9.
2. Consume five units from asks (51,2),(52,1),(54,5).
3. Explain why a sequence gap invalidates post-gap state.

## Beginner bridge for Markets and Market Microstructure — Theory Notes

The lesson on markets and market microstructure theory notes asks which observable or state variable is being measured.
For markets and market microstructure theory notes, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of markets and market microstructure theory notes should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for markets and market microstructure theory notes] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For markets and market microstructure theory notes, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for markets and market microstructure theory notes connected to the research question.

### Numerical bridge

For markets and market microstructure theory notes, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for markets and market microstructure theory notes is one unit, while the relative change is $1/4=0.2500$.
For markets and market microstructure theory notes, this distinction matters whenever scale or units affect interpretation.

For markets and market microstructure theory notes, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For markets and market microstructure theory notes, the limiting case is obtained by setting the perturbation to zero.
The expected output for markets and market microstructure theory notes is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For markets and market microstructure theory notes, record the sampling frequency and timezone before calculating.
For markets and market microstructure theory notes, record whether observations are synthetic, historical, or live.
For markets and market microstructure theory notes, state whether parameters are known, estimated, or calibrated.
For markets and market microstructure theory notes, state which data were available at the decision timestamp.
For markets and market microstructure theory notes, declare the currency, unit scale, and annualization convention.
For markets and market microstructure theory notes, distinguish a conditional model statement from an empirical claim.
For markets and market microstructure theory notes, write the boundary case that should be true at zero exposure.
For markets and market microstructure theory notes, write the perturbation whose direction has a known interpretation.
For markets and market microstructure theory notes, store the configuration and random seed when randomness is used.
For markets and market microstructure theory notes, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for markets and market microstructure theory notes | Failure signal | markets and market microstructure theory notes |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | markets and market microstructure theory notes |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | markets and market microstructure theory notes |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | markets and market microstructure theory notes |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | markets and market microstructure theory notes |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | markets and market microstructure theory notes |

### Implementation bridge

For markets and market microstructure theory notes, connect the equation to the matching function under `src/quantxyz/`.
For markets and market microstructure theory notes, test one analytical value and one invalid input. For markets and market microstructure theory notes, compare
the library output with an independently written reference, not a copied expression.
For markets and market microstructure theory notes, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For markets and market microstructure theory notes, a plausible result can still fail because the sample was revised after
the decision time. For markets and market microstructure theory notes, dependence can invalidate an independent-error
formula. For markets and market microstructure theory notes, omitted fees or constraints can reverse an economic conclusion.
For markets and market microstructure theory notes, a calibrated parameter can fit the sample while failing out of sample.
For markets and market microstructure theory notes, synthetic data can verify a code path but cannot prove a market edge.
For markets and market microstructure theory notes, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For markets and market microstructure theory notes, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For markets and market microstructure theory notes, recompute the example after increasing the reference input by 10%.
For markets and market microstructure theory notes, explain whether the absolute and relative conclusions agree. For
markets and market microstructure theory notes, add a test for the zero-input boundary and one test for a non-finite value.
For markets and market microstructure theory notes, finish with one sentence describing what this note does not prove.

## Additional worked checks for Markets and Market Microstructure — Theory Notes

For markets and market microstructure theory notes, calculate the output with the reference input and write the unit beside the result.
For markets and market microstructure theory notes, repeat the calculation after increasing the first input by one percent.
For markets and market microstructure theory notes, compare the absolute response with the response measured in relative units.
For markets and market microstructure theory notes, identify the parameter that controls scale and the parameter that controls direction.
For markets and market microstructure theory notes, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For markets and market microstructure theory notes, verify that the data timestamp precedes the decision timestamp.
For markets and market microstructure theory notes, test a zero-exposure case and record the expected limiting value.
For markets and market microstructure theory notes, test a negative or invalid input and require an explicit failure.
For markets and market microstructure theory notes, inspect whether rounding changes the sign of the final quantity.
For markets and market microstructure theory notes, preserve the unrounded intermediate value in the notebook output.
For markets and market microstructure theory notes, compare the implementation with a second independently written calculation.
For markets and market microstructure theory notes, report the tolerance before comparing floating-point values.
For markets and market microstructure theory notes, record the random seed only when a random draw is actually used.
For markets and market microstructure theory notes, document the sample frequency and timezone in the experiment metadata.
For markets and market microstructure theory notes, distinguish a model assumption from a fact observed in data.
For markets and market microstructure theory notes, explain which failure mode would make the formula economically misleading.
For markets and market microstructure theory notes, add a sensitivity row for a small positive perturbation.
For markets and market microstructure theory notes, add a sensitivity row for a small negative perturbation.
For markets and market microstructure theory notes, verify that units remain consistent after annualization or rescaling.
For markets and market microstructure theory notes, state whether dependence between observations changes the uncertainty calculation.
For markets and market microstructure theory notes, identify a possible look-ahead path and the timestamp check that blocks it.
For markets and market microstructure theory notes, identify a possible survivorship path and the universe check that blocks it.
For markets and market microstructure theory notes, state what synthetic data can test and what it cannot establish.
For markets and market microstructure theory notes, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For markets and market microstructure theory notes, write one unit test for a known analytical value.
For markets and market microstructure theory notes, write one invariant test for a boundary or conservation relationship.
For markets and market microstructure theory notes, write one negative test for malformed input.
For markets and market microstructure theory notes, store the configuration hash beside the output artifact.
For markets and market microstructure theory notes, reproduce the calculation from a clean checkout before interpreting it.
For markets and market microstructure theory notes, finish by stating the evidence threshold required for a stronger claim.
