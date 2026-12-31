# Track 06 overview — derivatives and volatility hierarchy

This overview explains how the ten sub-tracks connect. The assumptions are
European exercise for the BSM bridge, deterministic synthetic inputs, and
explicit numerical error controls. The later exotic and stochastic-volatility
lessons relax these assumptions rather than silently reusing the closed form.

The central parity example uses $S_0=K=100$, $r=0.05$, $T=1$, and
$\sigma=0.20$. It gives $d_1=0.35$, $d_2=0.15$,
$N(d_1)=0.636831$, $N(d_2)=0.559618$, call value
$C_0=10.450584$, and put value $P_0=5.573526$.
The parity difference is $C_0-P_0=4.87705755$ under these no-dividend inputs.

The dependency graph is:

```mermaid
flowchart TD
    A[6.1 Payoffs] --> B[6.2 Trees]
    B --> C[6.3 PDE]
    C --> D[6.5 Greeks]
    D --> E[6.7 Implied volatility]
    E --> F[6.8 Surfaces]
```

Each sub-track repeats the sequence intuition, definitions, derivation, worked
numbers, pitfalls, and code bridge. The notebooks use `src/quantxyz` and
assert the identities stated in the notes.

## Beginner bridge for Track 06 overview — derivatives and volatility hierarchy

The lesson on track 06 overview derivatives and volatility hierarchy asks which observable or state variable is being measured.
For track 06 overview derivatives and volatility hierarchy, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of track 06 overview derivatives and volatility hierarchy should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for track 06 overview derivatives and volatility hierarchy] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For track 06 overview derivatives and volatility hierarchy, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for track 06 overview derivatives and volatility hierarchy connected to the research question.

### Numerical bridge

For track 06 overview derivatives and volatility hierarchy, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for track 06 overview derivatives and volatility hierarchy is one unit, while the relative change is $1/3=0.3333$.
For track 06 overview derivatives and volatility hierarchy, this distinction matters whenever scale or units affect interpretation.

For track 06 overview derivatives and volatility hierarchy, the hand calculation is

$$

\Delta x=(4)-3=1.

$$

For track 06 overview derivatives and volatility hierarchy, the limiting case is obtained by setting the perturbation to zero.
The expected output for track 06 overview derivatives and volatility hierarchy is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For track 06 overview derivatives and volatility hierarchy, record the sampling frequency and timezone before calculating.
For track 06 overview derivatives and volatility hierarchy, record whether observations are synthetic, historical, or live.
For track 06 overview derivatives and volatility hierarchy, state whether parameters are known, estimated, or calibrated.
For track 06 overview derivatives and volatility hierarchy, state which data were available at the decision timestamp.
For track 06 overview derivatives and volatility hierarchy, declare the currency, unit scale, and annualization convention.
For track 06 overview derivatives and volatility hierarchy, distinguish a conditional model statement from an empirical claim.
For track 06 overview derivatives and volatility hierarchy, write the boundary case that should be true at zero exposure.
For track 06 overview derivatives and volatility hierarchy, write the perturbation whose direction has a known interpretation.
For track 06 overview derivatives and volatility hierarchy, store the configuration and random seed when randomness is used.
For track 06 overview derivatives and volatility hierarchy, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for track 06 overview derivatives and volatility hierarchy | Failure signal | track 06 overview derivatives and volatility hierarchy |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | track 06 overview derivatives and volatility hierarchy |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | track 06 overview derivatives and volatility hierarchy |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | track 06 overview derivatives and volatility hierarchy |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | track 06 overview derivatives and volatility hierarchy |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | track 06 overview derivatives and volatility hierarchy |

### Implementation bridge

For track 06 overview derivatives and volatility hierarchy, connect the equation to the matching function under `src/quantxyz/`.
For track 06 overview derivatives and volatility hierarchy, test one analytical value and one invalid input. For track 06 overview derivatives and volatility hierarchy, compare
the library output with an independently written reference, not a copied expression.
For track 06 overview derivatives and volatility hierarchy, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For track 06 overview derivatives and volatility hierarchy, a plausible result can still fail because the sample was revised after
the decision time. For track 06 overview derivatives and volatility hierarchy, dependence can invalidate an independent-error
formula. For track 06 overview derivatives and volatility hierarchy, omitted fees or constraints can reverse an economic conclusion.
For track 06 overview derivatives and volatility hierarchy, a calibrated parameter can fit the sample while failing out of sample.
For track 06 overview derivatives and volatility hierarchy, synthetic data can verify a code path but cannot prove a market edge.
For track 06 overview derivatives and volatility hierarchy, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For track 06 overview derivatives and volatility hierarchy, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For track 06 overview derivatives and volatility hierarchy, recompute the example after increasing the reference input by 10%.
For track 06 overview derivatives and volatility hierarchy, explain whether the absolute and relative conclusions agree. For
track 06 overview derivatives and volatility hierarchy, add a test for the zero-input boundary and one test for a non-finite value.
For track 06 overview derivatives and volatility hierarchy, finish with one sentence describing what this note does not prove.

## Additional worked checks for Track 06 overview — derivatives and volatility hierarchy

For track 06 overview derivatives and volatility hierarchy, calculate the output with the reference input and write the unit beside the result.
For track 06 overview derivatives and volatility hierarchy, repeat the calculation after increasing the first input by one percent.
For track 06 overview derivatives and volatility hierarchy, compare the absolute response with the response measured in relative units.
For track 06 overview derivatives and volatility hierarchy, identify the parameter that controls scale and the parameter that controls direction.
For track 06 overview derivatives and volatility hierarchy, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For track 06 overview derivatives and volatility hierarchy, verify that the data timestamp precedes the decision timestamp.
For track 06 overview derivatives and volatility hierarchy, test a zero-exposure case and record the expected limiting value.
For track 06 overview derivatives and volatility hierarchy, test a negative or invalid input and require an explicit failure.
For track 06 overview derivatives and volatility hierarchy, inspect whether rounding changes the sign of the final quantity.
For track 06 overview derivatives and volatility hierarchy, preserve the unrounded intermediate value in the notebook output.
For track 06 overview derivatives and volatility hierarchy, compare the implementation with a second independently written calculation.
For track 06 overview derivatives and volatility hierarchy, report the tolerance before comparing floating-point values.
For track 06 overview derivatives and volatility hierarchy, record the random seed only when a random draw is actually used.
For track 06 overview derivatives and volatility hierarchy, document the sample frequency and timezone in the experiment metadata.
For track 06 overview derivatives and volatility hierarchy, distinguish a model assumption from a fact observed in data.
For track 06 overview derivatives and volatility hierarchy, explain which failure mode would make the formula economically misleading.
For track 06 overview derivatives and volatility hierarchy, add a sensitivity row for a small positive perturbation.
For track 06 overview derivatives and volatility hierarchy, add a sensitivity row for a small negative perturbation.
For track 06 overview derivatives and volatility hierarchy, verify that units remain consistent after annualization or rescaling.
For track 06 overview derivatives and volatility hierarchy, state whether dependence between observations changes the uncertainty calculation.
For track 06 overview derivatives and volatility hierarchy, identify a possible look-ahead path and the timestamp check that blocks it.
For track 06 overview derivatives and volatility hierarchy, identify a possible survivorship path and the universe check that blocks it.
For track 06 overview derivatives and volatility hierarchy, state what synthetic data can test and what it cannot establish.
For track 06 overview derivatives and volatility hierarchy, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For track 06 overview derivatives and volatility hierarchy, write one unit test for a known analytical value.
For track 06 overview derivatives and volatility hierarchy, write one invariant test for a boundary or conservation relationship.
For track 06 overview derivatives and volatility hierarchy, write one negative test for malformed input.
For track 06 overview derivatives and volatility hierarchy, store the configuration hash beside the output artifact.
For track 06 overview derivatives and volatility hierarchy, reproduce the calculation from a clean checkout before interpreting it.
For track 06 overview derivatives and volatility hierarchy, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for Track 06 overview — derivatives and volatility hierarchy

1. For track 06 overview derivatives and volatility hierarchy, define the target before looking at any computed output.
2. For track 06 overview derivatives and volatility hierarchy, write the input vector and preserve its ordering.
3. For track 06 overview derivatives and volatility hierarchy, record whether each quantity is a level, return, rate, price, or probability.
4. For track 06 overview derivatives and volatility hierarchy, state the time unit and the endpoint convention.
5. For track 06 overview derivatives and volatility hierarchy, separate deterministic arithmetic from random sampling.
6. For track 06 overview derivatives and volatility hierarchy, use a reference value that can be computed by hand.
7. For track 06 overview derivatives and volatility hierarchy, calculate the numerator before calculating the denominator.

For derivatives volatility overview, verify the payoff boundary before interpreting the price.
For derivatives volatility overview, record the model limitation beside the numerical result.
