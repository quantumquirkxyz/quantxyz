# Protocols, estimands, and falsification

## Assumptions

The protocol is fixed before evaluation, the estimand is defined independently
of the observed result, and synthetic examples are used when licensed data are
not available. Reproducibility does not by itself establish truth.

## 1. Research question

A research question must identify:

- population or market scope;
- observation unit;
- intervention or predictor;
- outcome;
- horizon;
- information boundary;
- evaluation metric;
- conditions under which the hypothesis would be rejected.

An informal question such as “does this signal work?” is not an estimand.

## 2. Estimand

An estimand is the quantity the study intends to learn. For a forecast model (f_\theta), one possible estimand is the expected test loss:

$$
\mathcal{L}(\theta)=\mathbb{E}\left[(Y_{t+h}-f_\theta(X_t))^2\right].
$$

The empirical estimate on a fixed test set (T) is

$$
\widehat{\mathcal{L}}_T(\theta)
=\frac{1}{|T|}\sum_{t\in T}(Y_{t+h}-f_\theta(X_t))^2.
$$

The expectation is theoretical; the empirical value is sample-dependent.

## 3. Falsification

A protocol should specify failure before results are seen. Examples:

- the model does not beat the naive baseline on the untouched test set;
- performance disappears under a plausible cost range;
- results are not stable across declared subperiods;
- a leakage audit cannot certify the information boundary;
- independent reproduction cannot regenerate the reported table.

A failed hypothesis is a useful research outcome. It should not be silently removed from the record.

## 4. Protocol order

1. Define target and units.
2. Freeze data-selection rules.
3. Choose validation splits.
4. Declare model family and tuning budget.
5. Declare metrics and cost model.
6. Declare robustness and stress tests.
7. Execute without changing the protocol in response to results.
8. Record deviations as amendments.

## 5. Research versus deployment

A research artifact may be deterministic and complete while still being unsuitable for production. Deployment requires operational controls, security review, monitoring, rollback, access management, and legal/compliance analysis.

## Beginner bridge for Protocols, estimands, and falsification

The lesson on protocols estimands and falsification asks which observable or state variable is being measured.
For protocols estimands and falsification, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of protocols estimands and falsification should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for protocols estimands and falsification] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For protocols estimands and falsification, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for protocols estimands and falsification connected to the research question.

### Numerical bridge

For protocols estimands and falsification, use a reference input of 7 units and a perturbed input of 8 units.
The absolute change for protocols estimands and falsification is one unit, while the relative change is $1/7=0.1429$.
For protocols estimands and falsification, this distinction matters whenever scale or units affect interpretation.

For protocols estimands and falsification, the hand calculation is

$$
\Delta x=(8)-7=1.
$$

For protocols estimands and falsification, the limiting case is obtained by setting the perturbation to zero.
The expected output for protocols estimands and falsification is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For protocols estimands and falsification, record the sampling frequency and timezone before calculating.
For protocols estimands and falsification, record whether observations are synthetic, historical, or live.
For protocols estimands and falsification, state whether parameters are known, estimated, or calibrated.
For protocols estimands and falsification, state which data were available at the decision timestamp.
For protocols estimands and falsification, declare the currency, unit scale, and annualization convention.
For protocols estimands and falsification, distinguish a conditional model statement from an empirical claim.
For protocols estimands and falsification, write the boundary case that should be true at zero exposure.
For protocols estimands and falsification, write the perturbation whose direction has a known interpretation.
For protocols estimands and falsification, store the configuration and random seed when randomness is used.
For protocols estimands and falsification, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for protocols estimands and falsification | Failure signal | protocols estimands and falsification |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | protocols estimands and falsification |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | protocols estimands and falsification |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | protocols estimands and falsification |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | protocols estimands and falsification |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | protocols estimands and falsification |

### Implementation bridge

For protocols estimands and falsification, connect the equation to the matching function under `src/quantxyz/`.
For protocols estimands and falsification, test one analytical value and one invalid input. For protocols estimands and falsification, compare
the library output with an independently written reference, not a copied expression.
For protocols estimands and falsification, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For protocols estimands and falsification, a plausible result can still fail because the sample was revised after
the decision time. For protocols estimands and falsification, dependence can invalidate an independent-error
formula. For protocols estimands and falsification, omitted fees or constraints can reverse an economic conclusion.
For protocols estimands and falsification, a calibrated parameter can fit the sample while failing out of sample.
For protocols estimands and falsification, synthetic data can verify a code path but cannot prove a market edge.
For protocols estimands and falsification, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For protocols estimands and falsification, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For protocols estimands and falsification, recompute the example after increasing the reference input by 10%.
For protocols estimands and falsification, explain whether the absolute and relative conclusions agree. For
protocols estimands and falsification, add a test for the zero-input boundary and one test for a non-finite value.
For protocols estimands and falsification, finish with one sentence describing what this note does not prove.

## Additional worked checks for Protocols, estimands, and falsification

For protocols estimands and falsification, calculate the output with the reference input and write the unit beside the result.
For protocols estimands and falsification, repeat the calculation after increasing the first input by one percent.
For protocols estimands and falsification, compare the absolute response with the response measured in relative units.
For protocols estimands and falsification, identify the parameter that controls scale and the parameter that controls direction.
For protocols estimands and falsification, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For protocols estimands and falsification, verify that the data timestamp precedes the decision timestamp.
For protocols estimands and falsification, test a zero-exposure case and record the expected limiting value.
For protocols estimands and falsification, test a negative or invalid input and require an explicit failure.
For protocols estimands and falsification, inspect whether rounding changes the sign of the final quantity.
For protocols estimands and falsification, preserve the unrounded intermediate value in the notebook output.
For protocols estimands and falsification, compare the implementation with a second independently written calculation.
For protocols estimands and falsification, report the tolerance before comparing floating-point values.
For protocols estimands and falsification, record the random seed only when a random draw is actually used.
For protocols estimands and falsification, document the sample frequency and timezone in the experiment metadata.
For protocols estimands and falsification, distinguish a model assumption from a fact observed in data.
For protocols estimands and falsification, explain which failure mode would make the formula economically misleading.
For protocols estimands and falsification, add a sensitivity row for a small positive perturbation.
For protocols estimands and falsification, add a sensitivity row for a small negative perturbation.
For protocols estimands and falsification, verify that units remain consistent after annualization or rescaling.
For protocols estimands and falsification, state whether dependence between observations changes the uncertainty calculation.
For protocols estimands and falsification, identify a possible look-ahead path and the timestamp check that blocks it.
For protocols estimands and falsification, identify a possible survivorship path and the universe check that blocks it.
For protocols estimands and falsification, state what synthetic data can test and what it cannot establish.
For protocols estimands and falsification, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For protocols estimands and falsification, write one unit test for a known analytical value.
For protocols estimands and falsification, write one invariant test for a boundary or conservation relationship.
For protocols estimands and falsification, write one negative test for malformed input.
For protocols estimands and falsification, store the configuration hash beside the output artifact.
For protocols estimands and falsification, reproduce the calculation from a clean checkout before interpreting it.
For protocols estimands and falsification, finish by stating the evidence threshold required for a stronger claim.
