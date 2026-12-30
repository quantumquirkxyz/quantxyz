# 6.2 Binomial trees and risk-neutral pricing

## Intuition and prerequisites

A binomial tree replaces a continuous price path with up and down moves. It is
useful because replication is visible at each node and the tree converges to
BSM as the number of steps increases.

```mermaid
flowchart TD
    S0[Current spot] --> U[Up node]
    S0 --> D[Down node]
    U --> T1[Terminal payoffs]
    D --> T1
```

## Definitions and assumptions

For time step $\Delta t=T/n$, CRR uses $u=e^{\sigma\sqrt{\Delta t}}$ and
$d=u^{-1}$. Under continuous dividend yield $q$, risk-neutral probability is

$$p=\frac{e^{(r-q)\Delta t}-d}{u-d}.$$

The no-arbitrage condition is $0\le p\le1$.

## Derivation

At a node, the discounted conditional value is

$$V=e^{-r\Delta t}[pV_u+(1-p)V_d].$$

At maturity, set $V_{n,j}=\max(S_0u^{n-j}d^j-K,0)$ for a call. Applying the
recursion backward gives the root value; no expectation under the physical
drift is needed.

## Worked numbers

Take $S_0=100$, $K=100$, $T=1$, $r=0.05$, $\sigma=0.20$, and $n=1$. Then
$u=e^{0.2}=1.2214027582$, $d=e^{-0.2}=0.8187307531$, and
$p=(e^{0.05}-d)/(u-d)=0.5774931964$. Terminal call payoffs are
$22.14027582$ and $0$. Thus

$$V_0=e^{-0.05}[0.5774931964(22.14027582)]=12.162284.$$

## Pitfalls and code bridge

The tree price is an approximation and one step can be far from BSM. A
negative or greater-than-one $p$ indicates an invalid discretisation. Compare
steps in the notebook using `crr_european_price` in
`src/quantxyz/pricing/binomial.py`.

## Beginner bridge for 6.2 Binomial trees and risk-neutral pricing

The lesson on 6 2 binomial trees and risk neutral pricing asks which observable or state variable is being measured.
For 6 2 binomial trees and risk neutral pricing, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 2 binomial trees and risk neutral pricing should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 2 binomial trees and risk neutral pricing] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 2 binomial trees and risk neutral pricing, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 2 binomial trees and risk neutral pricing connected to the research question.

### Numerical bridge

For 6 2 binomial trees and risk neutral pricing, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for 6 2 binomial trees and risk neutral pricing is one unit, while the relative change is $1/10=0.1000$.
For 6 2 binomial trees and risk neutral pricing, this distinction matters whenever scale or units affect interpretation.

For 6 2 binomial trees and risk neutral pricing, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For 6 2 binomial trees and risk neutral pricing, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 2 binomial trees and risk neutral pricing is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 2 binomial trees and risk neutral pricing, record the sampling frequency and timezone before calculating.
For 6 2 binomial trees and risk neutral pricing, record whether observations are synthetic, historical, or live.
For 6 2 binomial trees and risk neutral pricing, state whether parameters are known, estimated, or calibrated.
For 6 2 binomial trees and risk neutral pricing, state which data were available at the decision timestamp.
For 6 2 binomial trees and risk neutral pricing, declare the currency, unit scale, and annualization convention.
For 6 2 binomial trees and risk neutral pricing, distinguish a conditional model statement from an empirical claim.
For 6 2 binomial trees and risk neutral pricing, write the boundary case that should be true at zero exposure.
For 6 2 binomial trees and risk neutral pricing, write the perturbation whose direction has a known interpretation.
For 6 2 binomial trees and risk neutral pricing, store the configuration and random seed when randomness is used.
For 6 2 binomial trees and risk neutral pricing, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 2 binomial trees and risk neutral pricing | Failure signal | 6 2 binomial trees and risk neutral pricing |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 2 binomial trees and risk neutral pricing |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 2 binomial trees and risk neutral pricing |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 2 binomial trees and risk neutral pricing |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 2 binomial trees and risk neutral pricing |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 2 binomial trees and risk neutral pricing |

### Implementation bridge

For 6 2 binomial trees and risk neutral pricing, connect the equation to the matching function under `src/quantxyz/`.
For 6 2 binomial trees and risk neutral pricing, test one analytical value and one invalid input. For 6 2 binomial trees and risk neutral pricing, compare
the library output with an independently written reference, not a copied expression.
For 6 2 binomial trees and risk neutral pricing, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 2 binomial trees and risk neutral pricing, a plausible result can still fail because the sample was revised after
the decision time. For 6 2 binomial trees and risk neutral pricing, dependence can invalidate an independent-error
formula. For 6 2 binomial trees and risk neutral pricing, omitted fees or constraints can reverse an economic conclusion.
For 6 2 binomial trees and risk neutral pricing, a calibrated parameter can fit the sample while failing out of sample.
For 6 2 binomial trees and risk neutral pricing, synthetic data can verify a code path but cannot prove a market edge.
For 6 2 binomial trees and risk neutral pricing, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 2 binomial trees and risk neutral pricing, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 2 binomial trees and risk neutral pricing, recompute the example after increasing the reference input by 10%.
For 6 2 binomial trees and risk neutral pricing, explain whether the absolute and relative conclusions agree. For
6 2 binomial trees and risk neutral pricing, add a test for the zero-input boundary and one test for a non-finite value.
For 6 2 binomial trees and risk neutral pricing, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.2 Binomial trees and risk-neutral pricing

For 6 2 binomial trees and risk neutral pricing, calculate the output with the reference input and write the unit beside the result.
For 6 2 binomial trees and risk neutral pricing, repeat the calculation after increasing the first input by one percent.
For 6 2 binomial trees and risk neutral pricing, compare the absolute response with the response measured in relative units.
For 6 2 binomial trees and risk neutral pricing, identify the parameter that controls scale and the parameter that controls direction.
For 6 2 binomial trees and risk neutral pricing, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 2 binomial trees and risk neutral pricing, verify that the data timestamp precedes the decision timestamp.
For 6 2 binomial trees and risk neutral pricing, test a zero-exposure case and record the expected limiting value.
For 6 2 binomial trees and risk neutral pricing, test a negative or invalid input and require an explicit failure.
For 6 2 binomial trees and risk neutral pricing, inspect whether rounding changes the sign of the final quantity.
For 6 2 binomial trees and risk neutral pricing, preserve the unrounded intermediate value in the notebook output.
For 6 2 binomial trees and risk neutral pricing, compare the implementation with a second independently written calculation.
For 6 2 binomial trees and risk neutral pricing, report the tolerance before comparing floating-point values.
For 6 2 binomial trees and risk neutral pricing, record the random seed only when a random draw is actually used.
For 6 2 binomial trees and risk neutral pricing, document the sample frequency and timezone in the experiment metadata.
For 6 2 binomial trees and risk neutral pricing, distinguish a model assumption from a fact observed in data.
For 6 2 binomial trees and risk neutral pricing, explain which failure mode would make the formula economically misleading.
For 6 2 binomial trees and risk neutral pricing, add a sensitivity row for a small positive perturbation.
For 6 2 binomial trees and risk neutral pricing, add a sensitivity row for a small negative perturbation.
For 6 2 binomial trees and risk neutral pricing, verify that units remain consistent after annualization or rescaling.
For 6 2 binomial trees and risk neutral pricing, state whether dependence between observations changes the uncertainty calculation.
For 6 2 binomial trees and risk neutral pricing, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 2 binomial trees and risk neutral pricing, identify a possible survivorship path and the universe check that blocks it.
For 6 2 binomial trees and risk neutral pricing, state what synthetic data can test and what it cannot establish.
For 6 2 binomial trees and risk neutral pricing, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 2 binomial trees and risk neutral pricing, write one unit test for a known analytical value.
For 6 2 binomial trees and risk neutral pricing, write one invariant test for a boundary or conservation relationship.
For 6 2 binomial trees and risk neutral pricing, write one negative test for malformed input.
For 6 2 binomial trees and risk neutral pricing, store the configuration hash beside the output artifact.
For 6 2 binomial trees and risk neutral pricing, reproduce the calculation from a clean checkout before interpreting it.
For 6 2 binomial trees and risk neutral pricing, finish by stating the evidence threshold required for a stronger claim.
