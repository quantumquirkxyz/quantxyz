# SDE Discretization and Convergence

## Intuition and assumptions

An SDE has infinitely many possible paths, but a computer sees a finite grid.
Euler--Maruyama and Milstein approximate each transition. A strong experiment
must use the same Brownian increments for the approximation and exact reference;
otherwise it measures different randomness rather than discretization error.

## Formal error

For terminal time $T$ and shared noise,

$$
e_{\mathrm{strong}}(\Delta t)=
\left(\mathbb{E}\left[|S_T^{\Delta t}-S_T|^2\right]\right)^{1/2}.
$$

If $e(\Delta t)\approx C(\Delta t)^p$, a regression of $\log(e)$ on
$\log(\Delta t)$ estimates $p$.

## Complete numerical interpretation

Suppose halving the step produces errors $0.0800$ and $0.0283$. Their ratio is
$0.0800/0.0283=2.8269$. The implied order is

$$
p=\frac{\ln(2.8269)}{\ln(2)}=1.4999\approx1.5.
$$

This is an estimate from two measurements; it is not a proof of an asymptotic
order. The implementation uses exact GBM grid transitions and shared random
numbers, then asserts the expected qualitative ordering in tests.

## Beginner bridge for SDE Discretization and Convergence

The lesson on sde discretization and convergence asks which observable or state variable is being measured.
For sde discretization and convergence, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of sde discretization and convergence should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for sde discretization and convergence] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For sde discretization and convergence, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for sde discretization and convergence connected to the research question.

### Numerical bridge

For sde discretization and convergence, use a reference input of 2 units and a perturbed input of 3 units.
The absolute change for sde discretization and convergence is one unit, while the relative change is $1/2=0.5000$.
For sde discretization and convergence, this distinction matters whenever scale or units affect interpretation.

For sde discretization and convergence, the hand calculation is

$$
\Delta x=(3)-2=1.
$$

For sde discretization and convergence, the limiting case is obtained by setting the perturbation to zero.
The expected output for sde discretization and convergence is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For sde discretization and convergence, record the sampling frequency and timezone before calculating.
For sde discretization and convergence, record whether observations are synthetic, historical, or live.
For sde discretization and convergence, state whether parameters are known, estimated, or calibrated.
For sde discretization and convergence, state which data were available at the decision timestamp.
For sde discretization and convergence, declare the currency, unit scale, and annualization convention.
For sde discretization and convergence, distinguish a conditional model statement from an empirical claim.
For sde discretization and convergence, write the boundary case that should be true at zero exposure.
For sde discretization and convergence, write the perturbation whose direction has a known interpretation.
For sde discretization and convergence, store the configuration and random seed when randomness is used.
For sde discretization and convergence, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for sde discretization and convergence | Failure signal | sde discretization and convergence |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | sde discretization and convergence |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | sde discretization and convergence |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | sde discretization and convergence |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | sde discretization and convergence |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | sde discretization and convergence |

### Implementation bridge

For sde discretization and convergence, connect the equation to the matching function under `src/quantxyz/`.
For sde discretization and convergence, test one analytical value and one invalid input. For sde discretization and convergence, compare
the library output with an independently written reference, not a copied expression.
For sde discretization and convergence, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For sde discretization and convergence, a plausible result can still fail because the sample was revised after
the decision time. For sde discretization and convergence, dependence can invalidate an independent-error
formula. For sde discretization and convergence, omitted fees or constraints can reverse an economic conclusion.
For sde discretization and convergence, a calibrated parameter can fit the sample while failing out of sample.
For sde discretization and convergence, synthetic data can verify a code path but cannot prove a market edge.
For sde discretization and convergence, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For sde discretization and convergence, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For sde discretization and convergence, recompute the example after increasing the reference input by 10%.
For sde discretization and convergence, explain whether the absolute and relative conclusions agree. For
sde discretization and convergence, add a test for the zero-input boundary and one test for a non-finite value.
For sde discretization and convergence, finish with one sentence describing what this note does not prove.

## Additional worked checks for SDE Discretization and Convergence

For sde discretization and convergence, calculate the output with the reference input and write the unit beside the result.
For sde discretization and convergence, repeat the calculation after increasing the first input by one percent.
For sde discretization and convergence, compare the absolute response with the response measured in relative units.
For sde discretization and convergence, identify the parameter that controls scale and the parameter that controls direction.
For sde discretization and convergence, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For sde discretization and convergence, verify that the data timestamp precedes the decision timestamp.
For sde discretization and convergence, test a zero-exposure case and record the expected limiting value.
For sde discretization and convergence, test a negative or invalid input and require an explicit failure.
For sde discretization and convergence, inspect whether rounding changes the sign of the final quantity.
For sde discretization and convergence, preserve the unrounded intermediate value in the notebook output.
For sde discretization and convergence, compare the implementation with a second independently written calculation.
For sde discretization and convergence, report the tolerance before comparing floating-point values.
For sde discretization and convergence, record the random seed only when a random draw is actually used.
For sde discretization and convergence, document the sample frequency and timezone in the experiment metadata.
For sde discretization and convergence, distinguish a model assumption from a fact observed in data.
For sde discretization and convergence, explain which failure mode would make the formula economically misleading.
For sde discretization and convergence, add a sensitivity row for a small positive perturbation.
For sde discretization and convergence, add a sensitivity row for a small negative perturbation.
For sde discretization and convergence, verify that units remain consistent after annualization or rescaling.
For sde discretization and convergence, state whether dependence between observations changes the uncertainty calculation.
For sde discretization and convergence, identify a possible look-ahead path and the timestamp check that blocks it.
For sde discretization and convergence, identify a possible survivorship path and the universe check that blocks it.
For sde discretization and convergence, state what synthetic data can test and what it cannot establish.
For sde discretization and convergence, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For sde discretization and convergence, write one unit test for a known analytical value.
For sde discretization and convergence, write one invariant test for a boundary or conservation relationship.
For sde discretization and convergence, write one negative test for malformed input.
For sde discretization and convergence, store the configuration hash beside the output artifact.
For sde discretization and convergence, reproduce the calculation from a clean checkout before interpreting it.
For sde discretization and convergence, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for SDE Discretization and Convergence

1. For sde discretization and convergence, define the target before looking at any computed output.
2. For sde discretization and convergence, write the input vector and preserve its ordering.
3. For sde discretization and convergence, record whether each quantity is a level, return, rate, price, or probability.
4. For sde discretization and convergence, state the time unit and the endpoint convention.
5. For sde discretization and convergence, separate deterministic arithmetic from random sampling.
6. For sde discretization and convergence, use a reference value that can be computed by hand.
