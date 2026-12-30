# 11.3 Constant-product automated market maker

## Intuition

An automated market maker (AMM) quotes a trade from pool reserves instead of a
central limit order book. In the simplest model, reserves $x$ and $y$ satisfy
$xy=k$ immediately before and after a fee-free swap.

## Derivation

Assume a fee-free swap, continuous reserves, and no oracle, gas, or smart-
contract failure during the calculation.

If a trader adds $\Delta x$, the new reserve is $x'=x+\Delta x$. Conservation
of the invariant gives

$$
x'y'=xy=k,
\qquad y'=\frac{xy}{x+\Delta x}.
$$

The amount received is $\Delta y=y-y'$. The marginal price before the trade is
$p=y/x$; the average execution price is $\Delta y/\Delta x$ and is lower due
to curvature.

## Worked numbers

Let $x=y=1{,}000$ and $\Delta x=100$. Then $k=1{,}000{,}000$ and

$$
y'=\frac{1{,}000{,}000}{1{,}100}=909.090909,
\qquad
\Delta y=1{,}000-909.090909=90.909091.
$$

The average output per input is $90.909091/100=0.909091$, below the initial
price of $1$. This is price impact, not a guaranteed loss or profit.

## Pitfalls and bridge

Real pools include fees, discrete ticks, oracle risk, gas, MEV, and smart-
contract risk. The notebook plots the invariant curve and checks the invariant
after several synthetic swaps.

## Beginner bridge for 11.3 Constant-product automated market maker

The lesson on 11 3 constant product automated market maker asks which observable or state variable is being measured.
For 11 3 constant product automated market maker, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 11 3 constant product automated market maker should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 11 3 constant product automated market maker] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 11 3 constant product automated market maker, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 11 3 constant product automated market maker connected to the research question.

### Numerical bridge

For 11 3 constant product automated market maker, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 11 3 constant product automated market maker is one unit, while the relative change is $1/9=0.1111$.
For 11 3 constant product automated market maker, this distinction matters whenever scale or units affect interpretation.

For 11 3 constant product automated market maker, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 11 3 constant product automated market maker, the limiting case is obtained by setting the perturbation to zero.
The expected output for 11 3 constant product automated market maker is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 11 3 constant product automated market maker, record the sampling frequency and timezone before calculating.
For 11 3 constant product automated market maker, record whether observations are synthetic, historical, or live.
For 11 3 constant product automated market maker, state whether parameters are known, estimated, or calibrated.
For 11 3 constant product automated market maker, state which data were available at the decision timestamp.
For 11 3 constant product automated market maker, declare the currency, unit scale, and annualization convention.
For 11 3 constant product automated market maker, distinguish a conditional model statement from an empirical claim.
For 11 3 constant product automated market maker, write the boundary case that should be true at zero exposure.
For 11 3 constant product automated market maker, write the perturbation whose direction has a known interpretation.
For 11 3 constant product automated market maker, store the configuration and random seed when randomness is used.
For 11 3 constant product automated market maker, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 11 3 constant product automated market maker | Failure signal | 11 3 constant product automated market maker |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 11 3 constant product automated market maker |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 11 3 constant product automated market maker |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 11 3 constant product automated market maker |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 11 3 constant product automated market maker |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 11 3 constant product automated market maker |

### Implementation bridge

For 11 3 constant product automated market maker, connect the equation to the matching function under `src/quantxyz/`.
For 11 3 constant product automated market maker, test one analytical value and one invalid input. For 11 3 constant product automated market maker, compare
the library output with an independently written reference, not a copied expression.
For 11 3 constant product automated market maker, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 11 3 constant product automated market maker, a plausible result can still fail because the sample was revised after
the decision time. For 11 3 constant product automated market maker, dependence can invalidate an independent-error
formula. For 11 3 constant product automated market maker, omitted fees or constraints can reverse an economic conclusion.
For 11 3 constant product automated market maker, a calibrated parameter can fit the sample while failing out of sample.
For 11 3 constant product automated market maker, synthetic data can verify a code path but cannot prove a market edge.
For 11 3 constant product automated market maker, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 11 3 constant product automated market maker, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 11 3 constant product automated market maker, recompute the example after increasing the reference input by 10%.
For 11 3 constant product automated market maker, explain whether the absolute and relative conclusions agree. For
11 3 constant product automated market maker, add a test for the zero-input boundary and one test for a non-finite value.
For 11 3 constant product automated market maker, finish with one sentence describing what this note does not prove.

## Additional worked checks for 11.3 Constant-product automated market maker

For 11 3 constant product automated market maker, calculate the output with the reference input and write the unit beside the result.
For 11 3 constant product automated market maker, repeat the calculation after increasing the first input by one percent.
For 11 3 constant product automated market maker, compare the absolute response with the response measured in relative units.
For 11 3 constant product automated market maker, identify the parameter that controls scale and the parameter that controls direction.
For 11 3 constant product automated market maker, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 11 3 constant product automated market maker, verify that the data timestamp precedes the decision timestamp.
For 11 3 constant product automated market maker, test a zero-exposure case and record the expected limiting value.
For 11 3 constant product automated market maker, test a negative or invalid input and require an explicit failure.
For 11 3 constant product automated market maker, inspect whether rounding changes the sign of the final quantity.
For 11 3 constant product automated market maker, preserve the unrounded intermediate value in the notebook output.
For 11 3 constant product automated market maker, compare the implementation with a second independently written calculation.
For 11 3 constant product automated market maker, report the tolerance before comparing floating-point values.
For 11 3 constant product automated market maker, record the random seed only when a random draw is actually used.
For 11 3 constant product automated market maker, document the sample frequency and timezone in the experiment metadata.
For 11 3 constant product automated market maker, distinguish a model assumption from a fact observed in data.
For 11 3 constant product automated market maker, explain which failure mode would make the formula economically misleading.
For 11 3 constant product automated market maker, add a sensitivity row for a small positive perturbation.
For 11 3 constant product automated market maker, add a sensitivity row for a small negative perturbation.
For 11 3 constant product automated market maker, verify that units remain consistent after annualization or rescaling.
For 11 3 constant product automated market maker, state whether dependence between observations changes the uncertainty calculation.
For 11 3 constant product automated market maker, identify a possible look-ahead path and the timestamp check that blocks it.
For 11 3 constant product automated market maker, identify a possible survivorship path and the universe check that blocks it.
For 11 3 constant product automated market maker, state what synthetic data can test and what it cannot establish.
For 11 3 constant product automated market maker, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 11 3 constant product automated market maker, write one unit test for a known analytical value.
For 11 3 constant product automated market maker, write one invariant test for a boundary or conservation relationship.
For 11 3 constant product automated market maker, write one negative test for malformed input.
For 11 3 constant product automated market maker, store the configuration hash beside the output artifact.
For 11 3 constant product automated market maker, reproduce the calculation from a clean checkout before interpreting it.
For 11 3 constant product automated market maker, finish by stating the evidence threshold required for a stronger claim.
