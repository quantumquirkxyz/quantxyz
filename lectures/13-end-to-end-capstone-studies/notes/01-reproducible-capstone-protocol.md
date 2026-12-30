# 13.1 Reproducible capstone protocol

## Intuition

A capstone is a research claim plus an executable audit trail. The claim must
state the estimand, data-generating assumptions, comparison, costs, risk, and
falsification rule before results are inspected.

## Protocol

1. State the question and estimand before selecting a model.
2. Pin the data manifest and record SHA-256 checksums.
3. Split data by time and define the information set at each timestamp.
4. Specify the baseline, model, costs, capacity, and risk limits.
5. Run deterministic tests and save figures, metrics, and environment metadata.
6. Reproduce the result from a clean checkout without changing the estimand.

## Worked checksum

The protocol treats the run identity as $R=H(\text{revision}\,\|\,\text{manifest}\,\|\,\text{configuration})$.

For byte strings `abc` and `abc `, the inputs differ by one byte, so their
SHA-256 digests differ. This is why a manifest records the exact file bytes,
not only a filename. A valid capstone reports the digest, revision, command,
and output paths together.

## Limitations

Reproducibility does not establish economic validity. A synthetic experiment
can verify a program while saying nothing about live liquidity or profitability.

## Beginner bridge for 13.1 Reproducible capstone protocol

The lesson on 13 1 reproducible capstone protocol asks which observable or state variable is being measured.
For 13 1 reproducible capstone protocol, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 13 1 reproducible capstone protocol should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 13 1 reproducible capstone protocol] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 13 1 reproducible capstone protocol, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 13 1 reproducible capstone protocol connected to the research question.

### Numerical bridge

For 13 1 reproducible capstone protocol, use a reference input of 8 units and a perturbed input of 9 units.
The absolute change for 13 1 reproducible capstone protocol is one unit, while the relative change is $1/8=0.1250$.
For 13 1 reproducible capstone protocol, this distinction matters whenever scale or units affect interpretation.

For 13 1 reproducible capstone protocol, the hand calculation is

$$
\Delta x=(9)-8=1.
$$

For 13 1 reproducible capstone protocol, the limiting case is obtained by setting the perturbation to zero.
The expected output for 13 1 reproducible capstone protocol is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 13 1 reproducible capstone protocol, record the sampling frequency and timezone before calculating.
For 13 1 reproducible capstone protocol, record whether observations are synthetic, historical, or live.
For 13 1 reproducible capstone protocol, state whether parameters are known, estimated, or calibrated.
For 13 1 reproducible capstone protocol, state which data were available at the decision timestamp.
For 13 1 reproducible capstone protocol, declare the currency, unit scale, and annualization convention.
For 13 1 reproducible capstone protocol, distinguish a conditional model statement from an empirical claim.
For 13 1 reproducible capstone protocol, write the boundary case that should be true at zero exposure.
For 13 1 reproducible capstone protocol, write the perturbation whose direction has a known interpretation.
For 13 1 reproducible capstone protocol, store the configuration and random seed when randomness is used.
For 13 1 reproducible capstone protocol, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 13 1 reproducible capstone protocol | Failure signal | 13 1 reproducible capstone protocol |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 13 1 reproducible capstone protocol |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 13 1 reproducible capstone protocol |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 13 1 reproducible capstone protocol |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 13 1 reproducible capstone protocol |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 13 1 reproducible capstone protocol |

### Implementation bridge

For 13 1 reproducible capstone protocol, connect the equation to the matching function under `src/quantxyz/`.
For 13 1 reproducible capstone protocol, test one analytical value and one invalid input. For 13 1 reproducible capstone protocol, compare
the library output with an independently written reference, not a copied expression.
For 13 1 reproducible capstone protocol, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 13 1 reproducible capstone protocol, a plausible result can still fail because the sample was revised after
the decision time. For 13 1 reproducible capstone protocol, dependence can invalidate an independent-error
formula. For 13 1 reproducible capstone protocol, omitted fees or constraints can reverse an economic conclusion.
For 13 1 reproducible capstone protocol, a calibrated parameter can fit the sample while failing out of sample.
For 13 1 reproducible capstone protocol, synthetic data can verify a code path but cannot prove a market edge.
For 13 1 reproducible capstone protocol, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 13 1 reproducible capstone protocol, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 13 1 reproducible capstone protocol, recompute the example after increasing the reference input by 10%.
For 13 1 reproducible capstone protocol, explain whether the absolute and relative conclusions agree. For
13 1 reproducible capstone protocol, add a test for the zero-input boundary and one test for a non-finite value.
For 13 1 reproducible capstone protocol, finish with one sentence describing what this note does not prove.

## Additional worked checks for 13.1 Reproducible capstone protocol

For 13 1 reproducible capstone protocol, calculate the output with the reference input and write the unit beside the result.
For 13 1 reproducible capstone protocol, repeat the calculation after increasing the first input by one percent.
For 13 1 reproducible capstone protocol, compare the absolute response with the response measured in relative units.
For 13 1 reproducible capstone protocol, identify the parameter that controls scale and the parameter that controls direction.
For 13 1 reproducible capstone protocol, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 13 1 reproducible capstone protocol, verify that the data timestamp precedes the decision timestamp.
For 13 1 reproducible capstone protocol, test a zero-exposure case and record the expected limiting value.
For 13 1 reproducible capstone protocol, test a negative or invalid input and require an explicit failure.
For 13 1 reproducible capstone protocol, inspect whether rounding changes the sign of the final quantity.
For 13 1 reproducible capstone protocol, preserve the unrounded intermediate value in the notebook output.
For 13 1 reproducible capstone protocol, compare the implementation with a second independently written calculation.
For 13 1 reproducible capstone protocol, report the tolerance before comparing floating-point values.
For 13 1 reproducible capstone protocol, record the random seed only when a random draw is actually used.
For 13 1 reproducible capstone protocol, document the sample frequency and timezone in the experiment metadata.
For 13 1 reproducible capstone protocol, distinguish a model assumption from a fact observed in data.
For 13 1 reproducible capstone protocol, explain which failure mode would make the formula economically misleading.
For 13 1 reproducible capstone protocol, add a sensitivity row for a small positive perturbation.
For 13 1 reproducible capstone protocol, add a sensitivity row for a small negative perturbation.
For 13 1 reproducible capstone protocol, verify that units remain consistent after annualization or rescaling.
For 13 1 reproducible capstone protocol, state whether dependence between observations changes the uncertainty calculation.
For 13 1 reproducible capstone protocol, identify a possible look-ahead path and the timestamp check that blocks it.
For 13 1 reproducible capstone protocol, identify a possible survivorship path and the universe check that blocks it.
For 13 1 reproducible capstone protocol, state what synthetic data can test and what it cannot establish.
For 13 1 reproducible capstone protocol, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 13 1 reproducible capstone protocol, write one unit test for a known analytical value.
For 13 1 reproducible capstone protocol, write one invariant test for a boundary or conservation relationship.
For 13 1 reproducible capstone protocol, write one negative test for malformed input.
For 13 1 reproducible capstone protocol, store the configuration hash beside the output artifact.
For 13 1 reproducible capstone protocol, reproduce the calculation from a clean checkout before interpreting it.
For 13 1 reproducible capstone protocol, finish by stating the evidence threshold required for a stronger claim.

## Detailed verification record for 13.1 Reproducible capstone protocol

1. For 13 1 reproducible capstone protocol, define the target before looking at any computed output.
2. For 13 1 reproducible capstone protocol, write the input vector and preserve its ordering.
3. For 13 1 reproducible capstone protocol, record whether each quantity is a level, return, rate, price, or probability.
4. For 13 1 reproducible capstone protocol, state the time unit and the endpoint convention.
5. For 13 1 reproducible capstone protocol, separate deterministic arithmetic from random sampling.
6. For 13 1 reproducible capstone protocol, use a reference value that can be computed by hand.
7. For 13 1 reproducible capstone protocol, calculate the numerator before calculating the denominator.
8. For 13 1 reproducible capstone protocol, check the denominator is finite and non-zero.
