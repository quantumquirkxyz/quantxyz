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
## Wave 5 deepening: an auditable derivation

This extension treats **Model cards, publication, and scholarly traceability** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 12-data-and-research-engineering [lesson 12-data-and-research-engineering [lesson lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication]]. The example uses synthetic inputs and is not a claim about observed prices for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

### Complete arithmetic

1. Write the input values before applying an operation for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
3. Evaluate the numerator and denominator separately when division is present for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
$$

The equality is a parity check between the written derivation and the executable calculation for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
It should be rerun after changing a parameter, because a stale output is not evidence for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `27` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `28` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `29` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `30` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `31` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `32` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `33` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

8. A second implementation should reproduce the same result without copying the displayed answer for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
For this lesson, the relevant audit index is `34` (lesson `12-data-and-research-engineering`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
If observations overlap across train and test sets, the apparent precision may be leakage for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
If a model is calibrated on synthetic data only, external validity remains untested for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-03-model-cards-and-publication`).

## Model-card calculation

Consider a binary risk classifier evaluated on 100 point-in-time test cases.
The confusion counts are TP=18, FP=6, FN=12, and TN=64, which sum to 100.
Precision is $18/(18+6)=0.75$.
Recall is $18/(18+12)=0.60$.
Specificity is $64/(64+6)=0.9142857$.
The balanced accuracy is $(0.60+0.9142857)/2=0.7571429$.
These metrics answer different operational questions and must not be collapsed into one claim.
The model card names the decision threshold, positive class, population, horizon, and calibration sample.
It states that the counts are synthetic and do not support a deployment claim.

The limitations section records missingness, stale labels, class drift, and known excluded venues.
The provenance section links the test rows to a manifest digest and publication-time filter.
The replay section records the random seed, package lock, hardware-independent tolerances, and expected checksum.
The fairness or subgroup section reports metrics separately when the domain contains meaningful groups.
The monitoring section defines a trigger, such as recall falling below 0.50 for two consecutive reviewed windows.
The rollback section names the last approved model identifier and its compatible feature schema.
The publication must distinguish confidence intervals from point estimates.
For 18 successes in 30 positives, a binomial interval is wider than the point estimate and should be shown.
No metric is reported without its denominator and inclusion rule.
An independent reader can therefore reproduce the table and determine whether its intended use is justified.
The model card names the decision owner and the conditions under which deployment is forbidden.
Every reported metric carries its sample definition and uncertainty convention.
The paper appendix links each table to a deterministic generation command.
Claims are separated from observations so a reader can audit the inference boundary.
An unresolved limitation remains visible in the published artifact.
The release checklist requires a reviewer sign-off before the result is cited.
The signed record preserves the distinction between validation and authorization.
