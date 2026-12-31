# 6.3 The BSM PDE with and without dividends

## Intuition and prerequisites

The PDE is a local statement about how an option value changes with time and
spot. It follows from cancelling the random component of an option-plus-stock
portfolio. Prerequisites are Itô's lemma and a first-order hedge.

```mermaid
flowchart LR
    SDE[Spot SDE] --> Ito[Itô expansion]
    Ito --> Hedge[Delta hedge]
    Hedge --> PDE[No-dividend or dividend PDE]
```

## Definitions and assumptions

Assume $dS_t=\mu S_t\,dt+\sigma S_t\,dW_t$, constant $r$ and $\sigma$, frictionless
continuous trading, and a smooth European value $V(t,S)$. A continuous yield
$q$ is paid on the stock.

## Derivation

Itô gives

$dV=(V_t+\mu SV_S+\tfrac12\sigma^2S^2V_{SS})\,dt+\sigma SV_S\,dW_t.$

For $\Pi=-V+V_SS$, the diffusion cancels. Without dividends,
$d\Pi=(-V_t-\tfrac12\sigma^2S^2V_{SS})\,dt$ and $d\Pi=r(-V+SV_S)\,dt$.
Rearranging gives

$V_t+\tfrac12\sigma^2S^2V_{SS}+rSV_S-rV=0.$

With stock income $qS\,dt$, the hedged portfolio
$d\Pi=-dV+V_S\,dS$ receives the additional drift term $+qSV_S\,dt$ before the
terms are rearranged to the left-hand side, so the equation becomes

$V_t+\tfrac12\sigma^2S^2V_{SS}+(r-q)SV_S-rV=0.$

## Worked numbers

For a call at $S=100$, $\sigma=0.2$, $r=0.05$, $q=0.01$, and local derivatives
$V_t=-6$, $V_S=0.6$, $V_{SS}=0.02$, the PDE residual is
$-6+0.5(0.04)(10000)(0.02)+0.04(100)(0.6)-0.05V$.
The first three terms are $-6+4+2.4=0.4$, so the equation requires
$0.4-0.05V=0$, hence $V=8$ at this local point.

## Pitfalls and code bridge

Do not use $rSV_S$ when the model includes $q$; use $(r-q)SV_S$. The PDE is a
model equation, not a data identity. The full replication and hedge material is
in Domain 06, sub-track [6.5](../../6.5-greeks-and-hedging/notes/01-greeks.md);
the next link is [6.4](../../6.4-risk-neutral-expectation/notes/01-risk-neutral-expectation.md).

## Beginner bridge for 6.3 The BSM PDE with and without dividends

The lesson on 6 3 the bsm pde with and without dividends asks which observable or state variable is being measured.
For 6 3 the bsm pde with and without dividends, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 3 the bsm pde with and without dividends should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 3 the bsm pde with and without dividends] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 3 the bsm pde with and without dividends, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 3 the bsm pde with and without dividends connected to the research question.

### Numerical bridge

For 6 3 the bsm pde with and without dividends, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 6 3 the bsm pde with and without dividends is one unit, while the relative change is $1/5=0.2000$.
For 6 3 the bsm pde with and without dividends, this distinction matters whenever scale or units affect interpretation.

For 6 3 the bsm pde with and without dividends, the hand calculation is

$$

\Delta x=(6)-5=1.

$$

For 6 3 the bsm pde with and without dividends, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 3 the bsm pde with and without dividends is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 3 the bsm pde with and without dividends, record the sampling frequency and timezone before calculating.
For 6 3 the bsm pde with and without dividends, record whether observations are synthetic, historical, or live.
For 6 3 the bsm pde with and without dividends, state whether parameters are known, estimated, or calibrated.
For 6 3 the bsm pde with and without dividends, state which data were available at the decision timestamp.
For 6 3 the bsm pde with and without dividends, declare the currency, unit scale, and annualization convention.
For 6 3 the bsm pde with and without dividends, distinguish a conditional model statement from an empirical claim.
For 6 3 the bsm pde with and without dividends, write the boundary case that should be true at zero exposure.
For 6 3 the bsm pde with and without dividends, write the perturbation whose direction has a known interpretation.
For 6 3 the bsm pde with and without dividends, store the configuration and random seed when randomness is used.
For 6 3 the bsm pde with and without dividends, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 3 the bsm pde with and without dividends | Failure signal | 6 3 the bsm pde with and without dividends |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 3 the bsm pde with and without dividends |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 3 the bsm pde with and without dividends |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 3 the bsm pde with and without dividends |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 3 the bsm pde with and without dividends |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 3 the bsm pde with and without dividends |

### Implementation bridge

For 6 3 the bsm pde with and without dividends, connect the equation to the matching function under `src/quantxyz/`.
For 6 3 the bsm pde with and without dividends, test one analytical value and one invalid input. For 6 3 the bsm pde with and without dividends, compare
the library output with an independently written reference, not a copied expression.
For 6 3 the bsm pde with and without dividends, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 3 the bsm pde with and without dividends, a plausible result can still fail because the sample was revised after
the decision time. For 6 3 the bsm pde with and without dividends, dependence can invalidate an independent-error
formula. For 6 3 the bsm pde with and without dividends, omitted fees or constraints can reverse an economic conclusion.
For 6 3 the bsm pde with and without dividends, a calibrated parameter can fit the sample while failing out of sample.
For 6 3 the bsm pde with and without dividends, synthetic data can verify a code path but cannot prove a market edge.
For 6 3 the bsm pde with and without dividends, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 3 the bsm pde with and without dividends, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 3 the bsm pde with and without dividends, recompute the example after increasing the reference input by 10%.
For 6 3 the bsm pde with and without dividends, explain whether the absolute and relative conclusions agree. For
6 3 the bsm pde with and without dividends, add a test for the zero-input boundary and one test for a non-finite value.
For 6 3 the bsm pde with and without dividends, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.3 The BSM PDE with and without dividends

For 6 3 the bsm pde with and without dividends, calculate the output with the reference input and write the unit beside the result.
For 6 3 the bsm pde with and without dividends, repeat the calculation after increasing the first input by one percent.
For 6 3 the bsm pde with and without dividends, compare the absolute response with the response measured in relative units.
For 6 3 the bsm pde with and without dividends, identify the parameter that controls scale and the parameter that controls direction.
For 6 3 the bsm pde with and without dividends, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 3 the bsm pde with and without dividends, verify that the data timestamp precedes the decision timestamp.
For 6 3 the bsm pde with and without dividends, test a zero-exposure case and record the expected limiting value.
For 6 3 the bsm pde with and without dividends, test a negative or invalid input and require an explicit failure.
For 6 3 the bsm pde with and without dividends, inspect whether rounding changes the sign of the final quantity.
For 6 3 the bsm pde with and without dividends, preserve the unrounded intermediate value in the notebook output.
For 6 3 the bsm pde with and without dividends, compare the implementation with a second independently written calculation.
For 6 3 the bsm pde with and without dividends, report the tolerance before comparing floating-point values.
For 6 3 the bsm pde with and without dividends, record the random seed only when a random draw is actually used.
For 6 3 the bsm pde with and without dividends, document the sample frequency and timezone in the experiment metadata.
For 6 3 the bsm pde with and without dividends, distinguish a model assumption from a fact observed in data.
For 6 3 the bsm pde with and without dividends, explain which failure mode would make the formula economically misleading.
For 6 3 the bsm pde with and without dividends, add a sensitivity row for a small positive perturbation.
For 6 3 the bsm pde with and without dividends, add a sensitivity row for a small negative perturbation.
For 6 3 the bsm pde with and without dividends, verify that units remain consistent after annualization or rescaling.
For 6 3 the bsm pde with and without dividends, state whether dependence between observations changes the uncertainty calculation.
For 6 3 the bsm pde with and without dividends, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 3 the bsm pde with and without dividends, identify a possible survivorship path and the universe check that blocks it.
For 6 3 the bsm pde with and without dividends, state what synthetic data can test and what it cannot establish.
For 6 3 the bsm pde with and without dividends, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 3 the bsm pde with and without dividends, write one unit test for a known analytical value.
For 6 3 the bsm pde with and without dividends, write one invariant test for a boundary or conservation relationship.
For 6 3 the bsm pde with and without dividends, write one negative test for malformed input.
For 6 3 the bsm pde with and without dividends, store the configuration hash beside the output artifact.
For 6 3 the bsm pde with and without dividends, reproduce the calculation from a clean checkout before interpreting it.
For 6 3 the bsm pde with and without dividends, finish by stating the evidence threshold required for a stronger claim.
