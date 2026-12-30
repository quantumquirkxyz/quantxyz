# 6.1 Payoffs, discounting, and no-arbitrage bounds

## Intuition and prerequisites

An option is a contingent claim: its cash flow depends on a future state. This
note needs only algebra, exponentials, and the idea that two portfolios with
the same future cash flow must have the same price today.

```mermaid
flowchart LR
    A[Spot and strike] --> B[Payoff function]
    B --> C[Discount terminal cash flow]
    C --> D[Parity and bounds]
```

## Definitions and assumptions

For spot $S_T$ and strike $K$, a call payoff is

$$C_T=(S_T-K)^+,$$

and a put payoff is $P_T=(K-S_T)^+$. With continuously compounded rate $r$,
the discount factor is $D(0,T)=e^{-rT}$. Assume European exercise, no
transaction costs, and the ability to borrow and lend at $r$.

## Derivation

In every terminal state,

$$C_T+K=S_T+P_T.$$

Multiplying by $e^{-rT}$ and pricing identical cash flows gives

$$C_0+Ke^{-rT}=S_0+P_0,$$

or $C_0-P_0=S_0-Ke^{-rT}$. Since a call payoff is non-negative and no larger
than $S_T$, its price satisfies $0\le C_0\le S_0$. The put satisfies
$0\le P_0\le Ke^{-rT}$.

## Worked numbers

Let $S_0=100$, $K=105$, $r=0.04$, and $T=0.5$. First,
$e^{-rT}=e^{-0.02}=0.9801986733$. The discounted strike is
$105(0.9801986733)=102.9208606965$. Therefore the call lower bound is
$\max(100-102.9208606965,0)=0$, and the put upper bound is $102.9208606965$.

## Pitfalls, code bridge, and next link

Bounds are necessary, not sufficient for a tradable quote after costs. Confusing
$K$ with $Ke^{-rT}$ creates an arbitrage test error. Continue to
[6.2](../../6.2-binomial-trees/notes/01-crr-tree.md); the payoff helpers and BSM
implementation are in `src/quantxyz/pricing`.

## Beginner bridge for 6.1 Payoffs, discounting, and no-arbitrage bounds

The lesson on 6 1 payoffs discounting and no arbitrage bounds asks which observable or state variable is being measured.
For 6 1 payoffs discounting and no arbitrage bounds, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 1 payoffs discounting and no arbitrage bounds should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 1 payoffs discounting and no arbitrage bounds] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 1 payoffs discounting and no arbitrage bounds, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 1 payoffs discounting and no arbitrage bounds connected to the research question.

### Numerical bridge

For 6 1 payoffs discounting and no arbitrage bounds, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for 6 1 payoffs discounting and no arbitrage bounds is one unit, while the relative change is $1/3=0.3333$.
For 6 1 payoffs discounting and no arbitrage bounds, this distinction matters whenever scale or units affect interpretation.

For 6 1 payoffs discounting and no arbitrage bounds, the hand calculation is

$$
\Delta x=(4)-3=1.
$$

For 6 1 payoffs discounting and no arbitrage bounds, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 1 payoffs discounting and no arbitrage bounds is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 1 payoffs discounting and no arbitrage bounds, record the sampling frequency and timezone before calculating.
For 6 1 payoffs discounting and no arbitrage bounds, record whether observations are synthetic, historical, or live.
For 6 1 payoffs discounting and no arbitrage bounds, state whether parameters are known, estimated, or calibrated.
For 6 1 payoffs discounting and no arbitrage bounds, state which data were available at the decision timestamp.
For 6 1 payoffs discounting and no arbitrage bounds, declare the currency, unit scale, and annualization convention.
For 6 1 payoffs discounting and no arbitrage bounds, distinguish a conditional model statement from an empirical claim.
For 6 1 payoffs discounting and no arbitrage bounds, write the boundary case that should be true at zero exposure.
For 6 1 payoffs discounting and no arbitrage bounds, write the perturbation whose direction has a known interpretation.
For 6 1 payoffs discounting and no arbitrage bounds, store the configuration and random seed when randomness is used.
For 6 1 payoffs discounting and no arbitrage bounds, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 1 payoffs discounting and no arbitrage bounds | Failure signal | 6 1 payoffs discounting and no arbitrage bounds |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 1 payoffs discounting and no arbitrage bounds |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 1 payoffs discounting and no arbitrage bounds |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 1 payoffs discounting and no arbitrage bounds |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 1 payoffs discounting and no arbitrage bounds |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 1 payoffs discounting and no arbitrage bounds |

### Implementation bridge

For 6 1 payoffs discounting and no arbitrage bounds, connect the equation to the matching function under `src/quantxyz/`.
For 6 1 payoffs discounting and no arbitrage bounds, test one analytical value and one invalid input. For 6 1 payoffs discounting and no arbitrage bounds, compare
the library output with an independently written reference, not a copied expression.
For 6 1 payoffs discounting and no arbitrage bounds, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 1 payoffs discounting and no arbitrage bounds, a plausible result can still fail because the sample was revised after
the decision time. For 6 1 payoffs discounting and no arbitrage bounds, dependence can invalidate an independent-error
formula. For 6 1 payoffs discounting and no arbitrage bounds, omitted fees or constraints can reverse an economic conclusion.
For 6 1 payoffs discounting and no arbitrage bounds, a calibrated parameter can fit the sample while failing out of sample.
For 6 1 payoffs discounting and no arbitrage bounds, synthetic data can verify a code path but cannot prove a market edge.
For 6 1 payoffs discounting and no arbitrage bounds, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 1 payoffs discounting and no arbitrage bounds, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 1 payoffs discounting and no arbitrage bounds, recompute the example after increasing the reference input by 10%.
For 6 1 payoffs discounting and no arbitrage bounds, explain whether the absolute and relative conclusions agree. For
6 1 payoffs discounting and no arbitrage bounds, add a test for the zero-input boundary and one test for a non-finite value.
For 6 1 payoffs discounting and no arbitrage bounds, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.1 Payoffs, discounting, and no-arbitrage bounds

For 6 1 payoffs discounting and no arbitrage bounds, calculate the output with the reference input and write the unit beside the result.
For 6 1 payoffs discounting and no arbitrage bounds, repeat the calculation after increasing the first input by one percent.
For 6 1 payoffs discounting and no arbitrage bounds, compare the absolute response with the response measured in relative units.
For 6 1 payoffs discounting and no arbitrage bounds, identify the parameter that controls scale and the parameter that controls direction.
For 6 1 payoffs discounting and no arbitrage bounds, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 1 payoffs discounting and no arbitrage bounds, verify that the data timestamp precedes the decision timestamp.
For 6 1 payoffs discounting and no arbitrage bounds, test a zero-exposure case and record the expected limiting value.
For 6 1 payoffs discounting and no arbitrage bounds, test a negative or invalid input and require an explicit failure.
For 6 1 payoffs discounting and no arbitrage bounds, inspect whether rounding changes the sign of the final quantity.
For 6 1 payoffs discounting and no arbitrage bounds, preserve the unrounded intermediate value in the notebook output.
For 6 1 payoffs discounting and no arbitrage bounds, compare the implementation with a second independently written calculation.
For 6 1 payoffs discounting and no arbitrage bounds, report the tolerance before comparing floating-point values.
For 6 1 payoffs discounting and no arbitrage bounds, record the random seed only when a random draw is actually used.
For 6 1 payoffs discounting and no arbitrage bounds, document the sample frequency and timezone in the experiment metadata.
For 6 1 payoffs discounting and no arbitrage bounds, distinguish a model assumption from a fact observed in data.
For 6 1 payoffs discounting and no arbitrage bounds, explain which failure mode would make the formula economically misleading.
For 6 1 payoffs discounting and no arbitrage bounds, add a sensitivity row for a small positive perturbation.
For 6 1 payoffs discounting and no arbitrage bounds, add a sensitivity row for a small negative perturbation.
For 6 1 payoffs discounting and no arbitrage bounds, verify that units remain consistent after annualization or rescaling.
For 6 1 payoffs discounting and no arbitrage bounds, state whether dependence between observations changes the uncertainty calculation.
For 6 1 payoffs discounting and no arbitrage bounds, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 1 payoffs discounting and no arbitrage bounds, identify a possible survivorship path and the universe check that blocks it.
For 6 1 payoffs discounting and no arbitrage bounds, state what synthetic data can test and what it cannot establish.
For 6 1 payoffs discounting and no arbitrage bounds, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 1 payoffs discounting and no arbitrage bounds, write one unit test for a known analytical value.
For 6 1 payoffs discounting and no arbitrage bounds, write one invariant test for a boundary or conservation relationship.
For 6 1 payoffs discounting and no arbitrage bounds, write one negative test for malformed input.
For 6 1 payoffs discounting and no arbitrage bounds, store the configuration hash beside the output artifact.
For 6 1 payoffs discounting and no arbitrage bounds, reproduce the calculation from a clean checkout before interpreting it.
For 6 1 payoffs discounting and no arbitrage bounds, finish by stating the evidence threshold required for a stronger claim.
