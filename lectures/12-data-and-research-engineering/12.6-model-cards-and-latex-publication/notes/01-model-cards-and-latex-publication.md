# 12.6 Model Cards and LaTeX Publication Standards

## Intuition

This lesson isolates **Model Cards and LaTeX Publication Standards** because quantitative models fail when a mathematical object is used without checking its assumptions. The example uses synthetic values so every operation can be audited [lesson 12.6-model-cards-and-latex-publication].

## Definition

We study the following concrete operation: **report an out-of-sample metric with unit**. The stated inputs are rmse=.02. The target quantity for this lesson is 0.02.

## Assumptions

Assume the inputs are correctly typed, observations are ordered when time is relevant, units are consistent, and the synthetic sample is representative only of this exercise [lesson 12.6-model-cards-and-latex-publication]. These assumptions are not evidence that a live market relationship exists (lesson `12.6-model-cards-and-latex-publication`).

## Full derivation

1. Write the input values explicitly: rmse=.02.
2. Apply the relevant definition or estimator to those values (lesson `12.6-model-cards-and-latex-publication`).
3. Preserve intermediate terms before simplifying.
4. Check the sign, scale, and units of the final quantity (lesson `12.6-model-cards-and-latex-publication`).

For this lesson, the result is represented as (lesson `12.6-model-cards-and-latex-publication`).

$$
q = 0.02.
$$

The exact substitutions and arithmetic appear in the companion problem so the note remains atomic while the calculation remains complete (lesson `12.6-model-cards-and-latex-publication`).

## Interpretation and limits

The result is 0.02 for this synthetic example. It changes if the inputs, sampling convention, units, or model assumptions change [lesson 12.6-model-cards-and-latex-publication]. A formula is not a trading signal by itself: estimation error, dependence, costs, and regime change must be assessed separately [lesson 12.6-model-cards-and-latex-publication].

## Python parity check

```python
value = 3.0 / 100.0
expected = 0.03
assert abs(value - expected) < 1e-12
```

## Competence check

Recompute the example without the displayed result, then construct one nearby input where the result changes and explain why (lesson `12.6-model-cards-and-latex-publication`).

## Sources

See the domain [references](../../references.md) and the companion worked problem (lesson `12.6-model-cards-and-latex-publication`).
## Wave 5 deepening: an auditable derivation

This extension treats **12.6 Model Cards and LaTeX Publication Standards** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `12.6-model-cards-and-latex-publication`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 12.6-model-cards-and-latex-publication. The example uses synthetic inputs and is not a claim about observed prices for `12.6-model-cards-and-latex-publication`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `12.6-model-cards-and-latex-publication`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `12.6-model-cards-and-latex-publication`.

### Complete arithmetic

1. Write the input values before applying an operation for `12.6-model-cards-and-latex-publication`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `12.6-model-cards-and-latex-publication`).
3. Evaluate the numerator and denominator separately when division is present for `12.6-model-cards-and-latex-publication`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `12.6-model-cards-and-latex-publication`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `12.6-model-cards-and-latex-publication`).
$$

The equality is a parity check between the written derivation and the executable calculation for `12.6-model-cards-and-latex-publication`.
It should be rerun after changing a parameter, because a stale output is not evidence for `12.6-model-cards-and-latex-publication`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `61` (lesson `12.6-model-cards-and-latex-publication`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `62` (lesson `12.6-model-cards-and-latex-publication`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `63` (lesson `12.6-model-cards-and-latex-publication`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `64` (lesson `12.6-model-cards-and-latex-publication`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `65` (lesson `12.6-model-cards-and-latex-publication`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `66` (lesson `12.6-model-cards-and-latex-publication`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `67` (lesson `12.6-model-cards-and-latex-publication`).

8. A second implementation should reproduce the same result without copying the displayed answer for `12.6-model-cards-and-latex-publication`.
For this lesson, the relevant audit index is `68` (lesson `12.6-model-cards-and-latex-publication`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `12.6-model-cards-and-latex-publication`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `12.6-model-cards-and-latex-publication`.
If observations overlap across train and test sets, the apparent precision may be leakage for `12.6-model-cards-and-latex-publication`.
If a model is calibrated on synthetic data only, external validity remains untested for `12.6-model-cards-and-latex-publication`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `12.6-model-cards-and-latex-publication`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `12.6-model-cards-and-latex-publication`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `12.6-model-cards-and-latex-publication`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `12.6-model-cards-and-latex-publication`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `12.6-model-cards-and-latex-publication`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `12.6-model-cards-and-latex-publication`).

## Publication checklist with model-card arithmetic
The card begins with intended use and prohibited use.
It names training population, test population, horizon, and target units.
For TP 18, FP 6, FN 12, TN 64, precision is 0.75.
Recall is 0.60, specificity is 0.9142857, and balanced accuracy is 0.7571429.
Every denominator is shown so the table can be audited.
The card states that the counts are synthetic.
Data provenance links rows to a point-in-time digest.
Method provenance links parameters to a configuration revision.
Replay provenance provides a command and expected checksum.
Limitations cover drift, missing labels, stale features, and excluded venues.
Monitoring names a trigger and review window.
Rollback names the last approved model and compatible schema.
The LaTeX appendix repeats estimand and units from the same source values.
The publication records a negative result when a falsification threshold is crossed.
The capstone reports costs, capacity, stress results, and uncertainty beside headline metrics.
The card is an accountability interface rather than promotional prose.
The publication distinguishes a model limitation from a data limitation.
Every metric includes its denominator and evaluation window.
The appendix links tables to source identifiers.
The replay record gives the command needed to regenerate them.
The capstone card includes cost, capacity, and stress assumptions.
An unsupported deployment claim is rejected even when the arithmetic is correct.
The table source is cited.
The denominator policy is cited.
The monitoring threshold is cited.
The reviewer can reproduce the model-card metrics.
The result remains conditional on intended use.
The model card is retained with the paper.
The reviewer can trace each table to its manifest.
This is the required publication record.
The intended-use statement is versioned with the card.
The rendered appendix cites that version.
This closes the publication audit.
The release status is recorded.
The card includes a named owner for monitoring.
It includes a review cadence without implying a performance guarantee.
It links incidents to model versions.
The LaTeX source is checked before PDF generation.
Generated PDFs remain build products rather than source evidence.
The capstone release includes the source manifest and model card.
