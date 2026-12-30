# Reproducibility and provenance

## 1. Reproducibility layers

A result is reproducible only when the relevant layers are preserved:

1. **Source** — repository revision and uncommitted-change status.
2. **Configuration** — parameters, seeds, paths, and feature definitions.
3. **Environment** — interpreter, package versions, operating system, and hardware assumptions.
4. **Data** — source, license, retrieval time, checksum, schema, filters, and revisions.
5. **Execution** — command, logs, exit status, runtime, and random-number policy.
6. **Artifacts** — tables, figures, reports, manifests, and checksums.

A code commit alone is not a complete provenance record.

## 2. Content hashes

For bytes (b), SHA-256 is

$$
h=\operatorname{SHA256}(b).
$$

A manifest can store ((\text{path},\text{size},h)) for every tracked artifact. A verifier recomputes (h) and fails if any byte differs.

The hash identifies content; it does not prove that the content is scientifically correct.

## 3. Stable run identifiers

Let (C) be a canonical serialization of configuration and (S) the source revision. A stable run identifier can be defined as

$$
\text{run\_id}=\operatorname{SHA256}(S\Vert C\Vert D),
$$

where (D) is the data-manifest identifier. Canonical serialization must specify key ordering, encoding, and treatment of whitespace.

## 4. Determinism

A deterministic experiment must control:

- random seed and generator algorithm;
- ordering of inputs;
- floating-point and parallel-reduction behavior;
- time zones and timestamp precision;
- external service responses;
- library and data revisions.

Determinism makes differences diagnosable; it does not eliminate model uncertainty.

## 5. Reproduction test

A clean reproduction should:

1. create a clean environment;
2. install locked dependencies;
3. verify the release manifest;
4. execute the declared command;
5. compare generated artifacts;
6. record any platform-specific tolerances;
7. preserve logs and exit status.

## Beginner bridge for Reproducibility and provenance

The lesson on reproducibility and provenance asks which observable or state variable is being measured.
For reproducibility and provenance, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of reproducibility and provenance should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for reproducibility and provenance] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For reproducibility and provenance, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for reproducibility and provenance connected to the research question.

### Numerical bridge

For reproducibility and provenance, use a reference input of 3 units and a perturbed input of 4 units.
The absolute change for reproducibility and provenance is one unit, while the relative change is $1/3=0.3333$.
For reproducibility and provenance, this distinction matters whenever scale or units affect interpretation.

For reproducibility and provenance, the hand calculation is

$$
\Delta x=(4)-3=1.
$$

For reproducibility and provenance, the limiting case is obtained by setting the perturbation to zero.
The expected output for reproducibility and provenance is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For reproducibility and provenance, record the sampling frequency and timezone before calculating.
For reproducibility and provenance, record whether observations are synthetic, historical, or live.
For reproducibility and provenance, state whether parameters are known, estimated, or calibrated.
For reproducibility and provenance, state which data were available at the decision timestamp.
For reproducibility and provenance, declare the currency, unit scale, and annualization convention.
For reproducibility and provenance, distinguish a conditional model statement from an empirical claim.
For reproducibility and provenance, write the boundary case that should be true at zero exposure.
For reproducibility and provenance, write the perturbation whose direction has a known interpretation.
For reproducibility and provenance, store the configuration and random seed when randomness is used.
For reproducibility and provenance, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for reproducibility and provenance | Failure signal | reproducibility and provenance |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | reproducibility and provenance |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | reproducibility and provenance |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | reproducibility and provenance |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | reproducibility and provenance |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | reproducibility and provenance |

### Implementation bridge

For reproducibility and provenance, connect the equation to the matching function under `src/quantxyz/`.
For reproducibility and provenance, test one analytical value and one invalid input. For reproducibility and provenance, compare
the library output with an independently written reference, not a copied expression.
For reproducibility and provenance, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For reproducibility and provenance, a plausible result can still fail because the sample was revised after
the decision time. For reproducibility and provenance, dependence can invalidate an independent-error
formula. For reproducibility and provenance, omitted fees or constraints can reverse an economic conclusion.
For reproducibility and provenance, a calibrated parameter can fit the sample while failing out of sample.
For reproducibility and provenance, synthetic data can verify a code path but cannot prove a market edge.
For reproducibility and provenance, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For reproducibility and provenance, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For reproducibility and provenance, recompute the example after increasing the reference input by 10%.
For reproducibility and provenance, explain whether the absolute and relative conclusions agree. For
reproducibility and provenance, add a test for the zero-input boundary and one test for a non-finite value.
For reproducibility and provenance, finish with one sentence describing what this note does not prove.

## Additional worked checks for Reproducibility and provenance

For reproducibility and provenance, calculate the output with the reference input and write the unit beside the result.
For reproducibility and provenance, repeat the calculation after increasing the first input by one percent.
For reproducibility and provenance, compare the absolute response with the response measured in relative units.
For reproducibility and provenance, identify the parameter that controls scale and the parameter that controls direction.
For reproducibility and provenance, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For reproducibility and provenance, verify that the data timestamp precedes the decision timestamp.
For reproducibility and provenance, test a zero-exposure case and record the expected limiting value.
For reproducibility and provenance, test a negative or invalid input and require an explicit failure.
For reproducibility and provenance, inspect whether rounding changes the sign of the final quantity.
For reproducibility and provenance, preserve the unrounded intermediate value in the notebook output.
For reproducibility and provenance, compare the implementation with a second independently written calculation.
For reproducibility and provenance, report the tolerance before comparing floating-point values.
For reproducibility and provenance, record the random seed only when a random draw is actually used.
For reproducibility and provenance, document the sample frequency and timezone in the experiment metadata.
For reproducibility and provenance, distinguish a model assumption from a fact observed in data.
For reproducibility and provenance, explain which failure mode would make the formula economically misleading.
For reproducibility and provenance, add a sensitivity row for a small positive perturbation.
For reproducibility and provenance, add a sensitivity row for a small negative perturbation.
For reproducibility and provenance, verify that units remain consistent after annualization or rescaling.
For reproducibility and provenance, state whether dependence between observations changes the uncertainty calculation.
For reproducibility and provenance, identify a possible look-ahead path and the timestamp check that blocks it.
For reproducibility and provenance, identify a possible survivorship path and the universe check that blocks it.
For reproducibility and provenance, state what synthetic data can test and what it cannot establish.
For reproducibility and provenance, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For reproducibility and provenance, write one unit test for a known analytical value.
For reproducibility and provenance, write one invariant test for a boundary or conservation relationship.
For reproducibility and provenance, write one negative test for malformed input.
For reproducibility and provenance, store the configuration hash beside the output artifact.
For reproducibility and provenance, reproduce the calculation from a clean checkout before interpreting it.
For reproducibility and provenance, finish by stating the evidence threshold required for a stronger claim.
