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

An estimand is the quantity the study intends to learn. For a forecast model (f_	heta), one possible estimand is the expected test loss:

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
## Wave 5 deepening: an auditable derivation

This extension treats **Protocols, estimands, and falsification** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 12-data-and-research-engineering [lesson 12-data-and-research-engineering [lesson lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification]]. The example uses synthetic inputs and is not a claim about observed prices for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

### Complete arithmetic

1. Write the input values before applying an operation for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
3. Evaluate the numerator and denominator separately when division is present for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
$$

The equality is a parity check between the written derivation and the executable calculation for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
It should be rerun after changing a parameter, because a stale output is not evidence for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `25` (lesson `12-data-and-research-engineering`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `26` (lesson `12-data-and-research-engineering`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `27` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `28` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `29` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `30` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `31` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

8. A second implementation should reproduce the same result without copying the displayed answer for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
For this lesson, the relevant audit index is `32` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
If observations overlap across train and test sets, the apparent precision may be leakage for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
If a model is calibrated on synthetic data only, external validity remains untested for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-01-protocols-estimands-and-falsification`).

## Concrete protocol calculation

Use a three-row synthetic test set with realized returns $(0.01,-0.02,0.03)$.
The naive forecast is zero, so its squared-error sum is $0.0001+0.0004+0.0009=0.0014$.
A candidate forecast $(0.00,-0.01,0.02)$ has errors $(0.01,-0.01,0.01)$.
Its squared-error sum is $3(0.0001)=0.0003$, and its MSE is $0.0001$.
The naive MSE is $0.0014/3=0.0004666667$.
The candidate therefore improves MSE by $0.0003666667$ on this fixture.
This arithmetic is a diagnostic example, not statistical evidence.

The pre-registration records the exact rows, units, horizon, and baseline.
It also records that the comparison is paired by timestamp rather than sorted by return.
The decision rule is “reject the candidate if test MSE is not lower than baseline MSE.”
If the result changes after seeing the test set, the protocol has been amended and the original result remains archived.
Falsification includes a cost-adjusted loss, a block bootstrap interval, and a second implementation.
The cost-adjusted loss adds $c|\Delta w_t|$ with $c=0.0005$ per unit turnover.
For turnover $(0.2,0.4,0.1)$, total cost is $0.0005(0.7)=0.00035$.
Subtracting this cost from an improvement of $0.0003666667$ leaves only $0.0000166667$.
That narrow margin demonstrates why costs belong in the estimand, not in a post-hoc footnote.
The manifest identifies the fixture by SHA-256 and records the interpreter version.
Replay succeeds only when the same manifest, protocol revision, and seed are supplied.
The model card links the metric to its population, horizon, known exclusions, and failure thresholds.
An independent reviewer should be able to recompute every number from these declarations.
The protocol also records the exact stopping rule used when a diagnostic fails.
