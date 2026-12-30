# 6.9 Path-dependent and American options

## Intuition and prerequisites

European payoff depends only on terminal spot. Barrier and Asian claims depend
on the path, while an American claim also allows the holder to choose exercise
time. This changes both state variables and numerical methods.

```mermaid
flowchart LR
    Path[Price path] --> Barrier[Barrier event]
    Path --> Average[Running average]
    Path --> Exercise[Exercise decision]
    Barrier --> Value[Path-dependent value]
    Average --> Value
    Exercise --> Value
```

## Definitions and assumptions

A down-and-out call with barrier $H$ pays $(S_T-K)^+$ only if
$\min_{0\le t\le T}S_t>H$. An American value satisfies

$$V(t,S)=\max\{\text{exercise payoff},\text{continuation value}\}.$$

## Derivation

For a discretised path $S_0,S_1,\ldots,S_n$, the arithmetic average is
$A_n=n^{-1}\sum_{j=1}^{n}S_j$. A barrier indicator is
$I=\mathbf1\{\min_jS_j>H\}$. A Monte Carlo payoff is therefore
$I(S_n-K)^+$, while an Asian call payoff is $(A_n-K)^+$.

## Worked numbers

For the path $(100,104,98,110)$ and $K=100$, the average is
$(104+98+110)/3=104$. An Asian call payoff is $104-100=4$. With barrier
$H=99$, the path minimum is $98$, so the down-and-out call payoff is $0$.

## Pitfalls and code bridge

Discrete barrier monitoring misses intrastep barrier crossings; American exercise
needs a continuation estimate. Do not reuse a European formula without stating
the exercise and monitoring convention. Continue by implementing a separate
Monte Carlo or least-squares method with its own tests.

## Beginner bridge for 6.9 Path-dependent and American options

The lesson on 6 9 path dependent and american options asks which observable or state variable is being measured.
For 6 9 path dependent and american options, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 6 9 path dependent and american options should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 6 9 path dependent and american options] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 6 9 path dependent and american options, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 6 9 path dependent and american options connected to the research question.

### Numerical bridge

For 6 9 path dependent and american options, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for 6 9 path dependent and american options is one unit, while the relative change is $1/4=0.2500$.
For 6 9 path dependent and american options, this distinction matters whenever scale or units affect interpretation.

For 6 9 path dependent and american options, the hand calculation is

$$
\Delta x=(5)-4=1.
$$

For 6 9 path dependent and american options, the limiting case is obtained by setting the perturbation to zero.
The expected output for 6 9 path dependent and american options is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 6 9 path dependent and american options, record the sampling frequency and timezone before calculating.
For 6 9 path dependent and american options, record whether observations are synthetic, historical, or live.
For 6 9 path dependent and american options, state whether parameters are known, estimated, or calibrated.
For 6 9 path dependent and american options, state which data were available at the decision timestamp.
For 6 9 path dependent and american options, declare the currency, unit scale, and annualization convention.
For 6 9 path dependent and american options, distinguish a conditional model statement from an empirical claim.
For 6 9 path dependent and american options, write the boundary case that should be true at zero exposure.
For 6 9 path dependent and american options, write the perturbation whose direction has a known interpretation.
For 6 9 path dependent and american options, store the configuration and random seed when randomness is used.
For 6 9 path dependent and american options, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 6 9 path dependent and american options | Failure signal | 6 9 path dependent and american options |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 6 9 path dependent and american options |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 6 9 path dependent and american options |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 6 9 path dependent and american options |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 6 9 path dependent and american options |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 6 9 path dependent and american options |

### Implementation bridge

For 6 9 path dependent and american options, connect the equation to the matching function under `src/quantxyz/`.
For 6 9 path dependent and american options, test one analytical value and one invalid input. For 6 9 path dependent and american options, compare
the library output with an independently written reference, not a copied expression.
For 6 9 path dependent and american options, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 6 9 path dependent and american options, a plausible result can still fail because the sample was revised after
the decision time. For 6 9 path dependent and american options, dependence can invalidate an independent-error
formula. For 6 9 path dependent and american options, omitted fees or constraints can reverse an economic conclusion.
For 6 9 path dependent and american options, a calibrated parameter can fit the sample while failing out of sample.
For 6 9 path dependent and american options, synthetic data can verify a code path but cannot prove a market edge.
For 6 9 path dependent and american options, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 6 9 path dependent and american options, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 6 9 path dependent and american options, recompute the example after increasing the reference input by 10%.
For 6 9 path dependent and american options, explain whether the absolute and relative conclusions agree. For
6 9 path dependent and american options, add a test for the zero-input boundary and one test for a non-finite value.
For 6 9 path dependent and american options, finish with one sentence describing what this note does not prove.

## Additional worked checks for 6.9 Path-dependent and American options

For 6 9 path dependent and american options, calculate the output with the reference input and write the unit beside the result.
For 6 9 path dependent and american options, repeat the calculation after increasing the first input by one percent.
For 6 9 path dependent and american options, compare the absolute response with the response measured in relative units.
For 6 9 path dependent and american options, identify the parameter that controls scale and the parameter that controls direction.
For 6 9 path dependent and american options, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 6 9 path dependent and american options, verify that the data timestamp precedes the decision timestamp.
For 6 9 path dependent and american options, test a zero-exposure case and record the expected limiting value.
For 6 9 path dependent and american options, test a negative or invalid input and require an explicit failure.
For 6 9 path dependent and american options, inspect whether rounding changes the sign of the final quantity.
For 6 9 path dependent and american options, preserve the unrounded intermediate value in the notebook output.
For 6 9 path dependent and american options, compare the implementation with a second independently written calculation.
For 6 9 path dependent and american options, report the tolerance before comparing floating-point values.
For 6 9 path dependent and american options, record the random seed only when a random draw is actually used.
For 6 9 path dependent and american options, document the sample frequency and timezone in the experiment metadata.
For 6 9 path dependent and american options, distinguish a model assumption from a fact observed in data.
For 6 9 path dependent and american options, explain which failure mode would make the formula economically misleading.
For 6 9 path dependent and american options, add a sensitivity row for a small positive perturbation.
For 6 9 path dependent and american options, add a sensitivity row for a small negative perturbation.
For 6 9 path dependent and american options, verify that units remain consistent after annualization or rescaling.
For 6 9 path dependent and american options, state whether dependence between observations changes the uncertainty calculation.
For 6 9 path dependent and american options, identify a possible look-ahead path and the timestamp check that blocks it.
For 6 9 path dependent and american options, identify a possible survivorship path and the universe check that blocks it.
For 6 9 path dependent and american options, state what synthetic data can test and what it cannot establish.
For 6 9 path dependent and american options, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 6 9 path dependent and american options, write one unit test for a known analytical value.
For 6 9 path dependent and american options, write one invariant test for a boundary or conservation relationship.
For 6 9 path dependent and american options, write one negative test for malformed input.
For 6 9 path dependent and american options, store the configuration hash beside the output artifact.
For 6 9 path dependent and american options, reproduce the calculation from a clean checkout before interpreting it.
For 6 9 path dependent and american options, finish by stating the evidence threshold required for a stronger claim.
