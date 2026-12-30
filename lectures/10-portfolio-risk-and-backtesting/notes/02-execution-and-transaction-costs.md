# Execution and transaction costs

## Assumptions

Execution examples use deterministic fills and explicit fees. Slippage and
latency are included only when stated; results do not imply venue performance.

## 1. Order lifecycle

A research order passes through distinct timestamps:

$$
t_{\text{signal}}
\rightarrow t_{\text{decision}}
\rightarrow t_{\text{submit}}
\rightarrow t_{\text{ack}}
\rightarrow t_{\text{fill}}
\rightarrow t_{\text{settle}}.
$$

A backtest that collapses these times can use information or liquidity that did not exist at the decision point.

## 2. Signed cash flow

Let side (s\in\{+1,-1\}) denote buy (+1) and sell (-1). For fill quantity (q>0) at price (p>0), signed cash flow is

$$
\Delta C=-sqp.
$$

A buy consumes cash; a sell supplies cash. If an explicit fee (f\ge0) is charged in currency units,

$$
\Delta C_{\text{net}}=-sqp-f.
$$

The ledger must reconcile order quantity to fills:

$$
0\le\sum_{j\in\mathcal{F}(o)}q_j\le q_o.
$$

Overfills are invalid. Unfilled orders are not necessarily errors; they are an execution outcome that must be reported.

## 3. Spread and slippage

For quoted bid (b) and ask (a), with (a\ge b>0),

$$
\text{spread}=a-b,
\qquad
\text{relative spread}=\frac{a-b}{(a+b)/2}.
$$

A market buy crossing the ask has execution price (p=a+delta), where (delta\ge0) represents adverse slippage. The implementation must specify whether (delta) is absolute currency/asset or a fraction of price.

## 4. Turnover and cost-aware return

For portfolio weights (w_t), one-way turnover is

$$
\operatorname{TO}_t=\frac12\sum_i|w_{i,t}-w_{i,t-1}|.
$$

If the proportional cost rate is (c), cost is (c\operatorname{TO}_t) in return units. A simple net return is

$$
r^{net}_t=w_{t-1}^\top r_t-c\operatorname{TO}_t.
$$

All terms are dimensionless. Never subtract a currency amount from a return without normalizing by equity.

## 5. Capacity

If a trade of notional (N) uses average daily volume (ADV), participation is

$$
\pi=N/ADV.
$$

A capacity policy should define a maximum participation (\pi_{max}). Passing a mathematical constraint does not imply executable liquidity: market impact, queue position, venue fragmentation, and adverse selection remain.

## Beginner bridge for Execution and transaction costs

The lesson on execution and transaction costs asks which observable or state variable is being measured.
For execution and transaction costs, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of execution and transaction costs should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for execution and transaction costs] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For execution and transaction costs, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for execution and transaction costs connected to the research question.

### Numerical bridge

For execution and transaction costs, use a reference input of 8 units and a perturbed input of 9 units.
The absolute change for execution and transaction costs is one unit, while the relative change is $1/8=0.1250$.
For execution and transaction costs, this distinction matters whenever scale or units affect interpretation.

For execution and transaction costs, the hand calculation is

$$
\Delta x=(9)-8=1.
$$

For execution and transaction costs, the limiting case is obtained by setting the perturbation to zero.
The expected output for execution and transaction costs is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For execution and transaction costs, record the sampling frequency and timezone before calculating.
For execution and transaction costs, record whether observations are synthetic, historical, or live.
For execution and transaction costs, state whether parameters are known, estimated, or calibrated.
For execution and transaction costs, state which data were available at the decision timestamp.
For execution and transaction costs, declare the currency, unit scale, and annualization convention.
For execution and transaction costs, distinguish a conditional model statement from an empirical claim.
For execution and transaction costs, write the boundary case that should be true at zero exposure.
For execution and transaction costs, write the perturbation whose direction has a known interpretation.
For execution and transaction costs, store the configuration and random seed when randomness is used.
For execution and transaction costs, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for execution and transaction costs | Failure signal | execution and transaction costs |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | execution and transaction costs |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | execution and transaction costs |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | execution and transaction costs |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | execution and transaction costs |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | execution and transaction costs |

### Implementation bridge

For execution and transaction costs, connect the equation to the matching function under `src/quantxyz/`.
For execution and transaction costs, test one analytical value and one invalid input. For execution and transaction costs, compare
the library output with an independently written reference, not a copied expression.
For execution and transaction costs, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For execution and transaction costs, a plausible result can still fail because the sample was revised after
the decision time. For execution and transaction costs, dependence can invalidate an independent-error
formula. For execution and transaction costs, omitted fees or constraints can reverse an economic conclusion.
For execution and transaction costs, a calibrated parameter can fit the sample while failing out of sample.
For execution and transaction costs, synthetic data can verify a code path but cannot prove a market edge.
For execution and transaction costs, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For execution and transaction costs, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For execution and transaction costs, recompute the example after increasing the reference input by 10%.
For execution and transaction costs, explain whether the absolute and relative conclusions agree. For
execution and transaction costs, add a test for the zero-input boundary and one test for a non-finite value.
For execution and transaction costs, finish with one sentence describing what this note does not prove.

## Additional worked checks for Execution and transaction costs

For execution and transaction costs, calculate the output with the reference input and write the unit beside the result.
For execution and transaction costs, repeat the calculation after increasing the first input by one percent.
For execution and transaction costs, compare the absolute response with the response measured in relative units.
For execution and transaction costs, identify the parameter that controls scale and the parameter that controls direction.
For execution and transaction costs, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For execution and transaction costs, verify that the data timestamp precedes the decision timestamp.
For execution and transaction costs, test a zero-exposure case and record the expected limiting value.
For execution and transaction costs, test a negative or invalid input and require an explicit failure.
For execution and transaction costs, inspect whether rounding changes the sign of the final quantity.
For execution and transaction costs, preserve the unrounded intermediate value in the notebook output.
For execution and transaction costs, compare the implementation with a second independently written calculation.
For execution and transaction costs, report the tolerance before comparing floating-point values.
For execution and transaction costs, record the random seed only when a random draw is actually used.
For execution and transaction costs, document the sample frequency and timezone in the experiment metadata.
For execution and transaction costs, distinguish a model assumption from a fact observed in data.
For execution and transaction costs, explain which failure mode would make the formula economically misleading.
For execution and transaction costs, add a sensitivity row for a small positive perturbation.
For execution and transaction costs, add a sensitivity row for a small negative perturbation.
For execution and transaction costs, verify that units remain consistent after annualization or rescaling.
For execution and transaction costs, state whether dependence between observations changes the uncertainty calculation.
For execution and transaction costs, identify a possible look-ahead path and the timestamp check that blocks it.
For execution and transaction costs, identify a possible survivorship path and the universe check that blocks it.
For execution and transaction costs, state what synthetic data can test and what it cannot establish.
For execution and transaction costs, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For execution and transaction costs, write one unit test for a known analytical value.
For execution and transaction costs, write one invariant test for a boundary or conservation relationship.
For execution and transaction costs, write one negative test for malformed input.
For execution and transaction costs, store the configuration hash beside the output artifact.
For execution and transaction costs, reproduce the calculation from a clean checkout before interpreting it.
For execution and transaction costs, finish by stating the evidence threshold required for a stronger claim.
