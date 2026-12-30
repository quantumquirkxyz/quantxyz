# Model cards, publication, and scholarly traceability

## 1. Model card minimum

A model card should state:

- model name and version;
- intended use;
- prohibited or unsupported uses;
- training and evaluation data;
- target definition and units;
- features and information boundary;
- assumptions;
- metrics and baselines;
- subgroup or regime analysis when relevant;
- limitations and known failure modes;
- monitoring and rollback expectations;
- authorship and review status.

A model card is not a marketing summary. It is a structured risk disclosure.

## 2. Figure traceability

Every published figure should map to:

$$
\text{figure}\rightarrow\text{script/notebook}\rightarrow\text{configuration}\rightarrow\text{data manifest}\rightarrow\text{source revision}.
$$

A reader should be able to identify which computation produced the displayed object.

## 3. Tables and uncertainty

A table should state:

- estimator definition;
- sample size;
- units;
- interval or standard-error convention;
- missing-value policy;
- selection procedure;
- whether the result was pre-specified.

A more precise decimal display does not imply more accurate knowledge.

## 4. Software and data citation

Cite the software version and the data source. Preserve the official URL, version, access date, license, and persistent identifier where available. Do not redistribute copyrighted Drive materials or commercial books; store bibliographic metadata and lawful links instead.

## 5. Publication claims

Use claim levels:

- **mechanical claim**: the code implements an equation;
- **synthetic claim**: the code behaves as expected on generated data;
- **empirical claim**: a specified dataset supports a result under a protocol;
- **deployment claim**: an operational system satisfies additional production controls.

Do not promote a synthetic or empirical result into a deployment claim without new evidence.

## Beginner bridge for Model cards, publication, and scholarly traceability

The lesson on model cards publication and scholarly traceability asks which observable or state variable is being measured.
For model cards publication and scholarly traceability, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of model cards publication and scholarly traceability should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for model cards publication and scholarly traceability] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For model cards publication and scholarly traceability, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for model cards publication and scholarly traceability connected to the research question.

### Numerical bridge

For model cards publication and scholarly traceability, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for model cards publication and scholarly traceability is one unit, while the relative change is $1/5=0.2000$.
For model cards publication and scholarly traceability, this distinction matters whenever scale or units affect interpretation.

For model cards publication and scholarly traceability, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For model cards publication and scholarly traceability, the limiting case is obtained by setting the perturbation to zero.
The expected output for model cards publication and scholarly traceability is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For model cards publication and scholarly traceability, record the sampling frequency and timezone before calculating.
For model cards publication and scholarly traceability, record whether observations are synthetic, historical, or live.
For model cards publication and scholarly traceability, state whether parameters are known, estimated, or calibrated.
For model cards publication and scholarly traceability, state which data were available at the decision timestamp.
For model cards publication and scholarly traceability, declare the currency, unit scale, and annualization convention.
For model cards publication and scholarly traceability, distinguish a conditional model statement from an empirical claim.
For model cards publication and scholarly traceability, write the boundary case that should be true at zero exposure.
For model cards publication and scholarly traceability, write the perturbation whose direction has a known interpretation.
For model cards publication and scholarly traceability, store the configuration and random seed when randomness is used.
For model cards publication and scholarly traceability, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for model cards publication and scholarly traceability | Failure signal | model cards publication and scholarly traceability |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | model cards publication and scholarly traceability |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | model cards publication and scholarly traceability |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | model cards publication and scholarly traceability |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | model cards publication and scholarly traceability |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | model cards publication and scholarly traceability |

### Implementation bridge

For model cards publication and scholarly traceability, connect the equation to the matching function under `src/quantxyz/`.
For model cards publication and scholarly traceability, test one analytical value and one invalid input. For model cards publication and scholarly traceability, compare
the library output with an independently written reference, not a copied expression.
For model cards publication and scholarly traceability, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For model cards publication and scholarly traceability, a plausible result can still fail because the sample was revised after
the decision time. For model cards publication and scholarly traceability, dependence can invalidate an independent-error
formula. For model cards publication and scholarly traceability, omitted fees or constraints can reverse an economic conclusion.
For model cards publication and scholarly traceability, a calibrated parameter can fit the sample while failing out of sample.
For model cards publication and scholarly traceability, synthetic data can verify a code path but cannot prove a market edge.
For model cards publication and scholarly traceability, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For model cards publication and scholarly traceability, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For model cards publication and scholarly traceability, recompute the example after increasing the reference input by 10%.
For model cards publication and scholarly traceability, explain whether the absolute and relative conclusions agree. For
model cards publication and scholarly traceability, add a test for the zero-input boundary and one test for a non-finite value.
For model cards publication and scholarly traceability, finish with one sentence describing what this note does not prove.

## Additional worked checks for Model cards, publication, and scholarly traceability

For model cards publication and scholarly traceability, calculate the output with the reference input and write the unit beside the result.
For model cards publication and scholarly traceability, repeat the calculation after increasing the first input by one percent.
For model cards publication and scholarly traceability, compare the absolute response with the response measured in relative units.
For model cards publication and scholarly traceability, identify the parameter that controls scale and the parameter that controls direction.
For model cards publication and scholarly traceability, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For model cards publication and scholarly traceability, verify that the data timestamp precedes the decision timestamp.
For model cards publication and scholarly traceability, test a zero-exposure case and record the expected limiting value.
For model cards publication and scholarly traceability, test a negative or invalid input and require an explicit failure.
For model cards publication and scholarly traceability, inspect whether rounding changes the sign of the final quantity.
For model cards publication and scholarly traceability, preserve the unrounded intermediate value in the notebook output.
For model cards publication and scholarly traceability, compare the implementation with a second independently written calculation.
For model cards publication and scholarly traceability, report the tolerance before comparing floating-point values.
For model cards publication and scholarly traceability, record the random seed only when a random draw is actually used.
For model cards publication and scholarly traceability, document the sample frequency and timezone in the experiment metadata.
For model cards publication and scholarly traceability, distinguish a model assumption from a fact observed in data.
For model cards publication and scholarly traceability, explain which failure mode would make the formula economically misleading.
For model cards publication and scholarly traceability, add a sensitivity row for a small positive perturbation.
For model cards publication and scholarly traceability, add a sensitivity row for a small negative perturbation.
For model cards publication and scholarly traceability, verify that units remain consistent after annualization or rescaling.
For model cards publication and scholarly traceability, state whether dependence between observations changes the uncertainty calculation.
For model cards publication and scholarly traceability, identify a possible look-ahead path and the timestamp check that blocks it.
For model cards publication and scholarly traceability, identify a possible survivorship path and the universe check that blocks it.
For model cards publication and scholarly traceability, state what synthetic data can test and what it cannot establish.
For model cards publication and scholarly traceability, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For model cards publication and scholarly traceability, write one unit test for a known analytical value.
For model cards publication and scholarly traceability, write one invariant test for a boundary or conservation relationship.
For model cards publication and scholarly traceability, write one negative test for malformed input.
For model cards publication and scholarly traceability, store the configuration hash beside the output artifact.
For model cards publication and scholarly traceability, reproduce the calculation from a clean checkout before interpreting it.
For model cards publication and scholarly traceability, finish by stating the evidence threshold required for a stronger claim.
