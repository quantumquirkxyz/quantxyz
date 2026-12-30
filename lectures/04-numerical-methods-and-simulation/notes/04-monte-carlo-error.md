# Monte Carlo Error and Confidence Intervals

## Intuition and assumptions

Monte Carlo replaces an expectation by an average of independent draws. Let
$Y_1,\ldots,Y_M$ be identically distributed with finite variance $\tau^2$.
Then $\bar Y$ is unbiased for $\mathbb{E}[Y]$ and has standard error
$\tau/\sqrt{M}$. Independence and finite variance are assumptions to check,
not automatic properties of a simulator.

## Calculation

For sample standard deviation $s=2.00$ and $M=10{,}000$,

$$
\operatorname{SE}(\bar Y)=\frac{s}{\sqrt{M}}
=\frac{2.00}{100}=0.0200.
$$

A normal approximation with multiplier $1.96$ gives a 95% interval half-width

$$
1.96(0.0200)=0.0392.
$$

Thus an estimate $\bar Y=5.10$ is reported as approximately
$[5.0608,5.1392]$, subject to the normal approximation and sampling assumptions.

## Failure modes

More paths reduce sampling error at rate $M^{-1/2}$, not linearly. Dependence,
heavy tails, poor random-number streams, and model bias are not fixed by adding
paths. The code reports both the estimate and standard error.

## Beginner bridge for Monte Carlo Error and Confidence Intervals

The lesson on monte carlo error and confidence intervals asks which observable or state variable is being measured.
For monte carlo error and confidence intervals, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of monte carlo error and confidence intervals should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for monte carlo error and confidence intervals] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For monte carlo error and confidence intervals, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for monte carlo error and confidence intervals connected to the research question.

### Numerical bridge

For monte carlo error and confidence intervals, use a reference input of 8 units and a perturbed input of 9 units.
The absolute change for monte carlo error and confidence intervals is one unit, while the relative change is $1/8=0.1250$.
For monte carlo error and confidence intervals, this distinction matters whenever scale or units affect interpretation.

For monte carlo error and confidence intervals, the hand calculation is

$$
\Delta x=(9)-8=1.
$$

For monte carlo error and confidence intervals, the limiting case is obtained by setting the perturbation to zero.
The expected output for monte carlo error and confidence intervals is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For monte carlo error and confidence intervals, record the sampling frequency and timezone before calculating.
For monte carlo error and confidence intervals, record whether observations are synthetic, historical, or live.
For monte carlo error and confidence intervals, state whether parameters are known, estimated, or calibrated.
For monte carlo error and confidence intervals, state which data were available at the decision timestamp.
For monte carlo error and confidence intervals, declare the currency, unit scale, and annualization convention.
For monte carlo error and confidence intervals, distinguish a conditional model statement from an empirical claim.
For monte carlo error and confidence intervals, write the boundary case that should be true at zero exposure.
For monte carlo error and confidence intervals, write the perturbation whose direction has a known interpretation.
For monte carlo error and confidence intervals, store the configuration and random seed when randomness is used.
For monte carlo error and confidence intervals, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for monte carlo error and confidence intervals | Failure signal | monte carlo error and confidence intervals |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | monte carlo error and confidence intervals |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | monte carlo error and confidence intervals |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | monte carlo error and confidence intervals |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | monte carlo error and confidence intervals |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | monte carlo error and confidence intervals |

### Implementation bridge

For monte carlo error and confidence intervals, connect the equation to the matching function under `src/quantxyz/`.
For monte carlo error and confidence intervals, test one analytical value and one invalid input. For monte carlo error and confidence intervals, compare
the library output with an independently written reference, not a copied expression.
For monte carlo error and confidence intervals, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For monte carlo error and confidence intervals, a plausible result can still fail because the sample was revised after
the decision time. For monte carlo error and confidence intervals, dependence can invalidate an independent-error
formula. For monte carlo error and confidence intervals, omitted fees or constraints can reverse an economic conclusion.
For monte carlo error and confidence intervals, a calibrated parameter can fit the sample while failing out of sample.
For monte carlo error and confidence intervals, synthetic data can verify a code path but cannot prove a market edge.
For monte carlo error and confidence intervals, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For monte carlo error and confidence intervals, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For monte carlo error and confidence intervals, recompute the example after increasing the reference input by 10%.
For monte carlo error and confidence intervals, explain whether the absolute and relative conclusions agree. For
monte carlo error and confidence intervals, add a test for the zero-input boundary and one test for a non-finite value.
For monte carlo error and confidence intervals, finish with one sentence describing what this note does not prove.

## Additional worked checks for Monte Carlo Error and Confidence Intervals

For monte carlo error and confidence intervals, calculate the output with the reference input and write the unit beside the result.
For monte carlo error and confidence intervals, repeat the calculation after increasing the first input by one percent.
For monte carlo error and confidence intervals, compare the absolute response with the response measured in relative units.
For monte carlo error and confidence intervals, identify the parameter that controls scale and the parameter that controls direction.
For monte carlo error and confidence intervals, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For monte carlo error and confidence intervals, verify that the data timestamp precedes the decision timestamp.
For monte carlo error and confidence intervals, test a zero-exposure case and record the expected limiting value.
For monte carlo error and confidence intervals, test a negative or invalid input and require an explicit failure.
For monte carlo error and confidence intervals, inspect whether rounding changes the sign of the final quantity.
For monte carlo error and confidence intervals, preserve the unrounded intermediate value in the notebook output.
For monte carlo error and confidence intervals, compare the implementation with a second independently written calculation.
For monte carlo error and confidence intervals, report the tolerance before comparing floating-point values.
For monte carlo error and confidence intervals, record the random seed only when a random draw is actually used.
For monte carlo error and confidence intervals, document the sample frequency and timezone in the experiment metadata.
For monte carlo error and confidence intervals, distinguish a model assumption from a fact observed in data.
For monte carlo error and confidence intervals, explain which failure mode would make the formula economically misleading.
For monte carlo error and confidence intervals, add a sensitivity row for a small positive perturbation.
For monte carlo error and confidence intervals, add a sensitivity row for a small negative perturbation.
For monte carlo error and confidence intervals, verify that units remain consistent after annualization or rescaling.
For monte carlo error and confidence intervals, state whether dependence between observations changes the uncertainty calculation.
For monte carlo error and confidence intervals, identify a possible look-ahead path and the timestamp check that blocks it.
For monte carlo error and confidence intervals, identify a possible survivorship path and the universe check that blocks it.
For monte carlo error and confidence intervals, state what synthetic data can test and what it cannot establish.
For monte carlo error and confidence intervals, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For monte carlo error and confidence intervals, write one unit test for a known analytical value.
For monte carlo error and confidence intervals, write one invariant test for a boundary or conservation relationship.
For monte carlo error and confidence intervals, write one negative test for malformed input.
For monte carlo error and confidence intervals, store the configuration hash beside the output artifact.
For monte carlo error and confidence intervals, reproduce the calculation from a clean checkout before interpreting it.
For monte carlo error and confidence intervals, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Monte Carlo Error and Confidence Intervals

1. For monte carlo error and confidence intervals, define the target before looking at any computed output.
2. For monte carlo error and confidence intervals, write the input vector and preserve its ordering.
3. For monte carlo error and confidence intervals, record whether each quantity is a level, return, rate, price, or probability.
4. For monte carlo error and confidence intervals, state the time unit and the endpoint convention.
5. For monte carlo error and confidence intervals, separate deterministic arithmetic from random sampling.
6. For monte carlo error and confidence intervals, use a reference value that can be computed by hand.
