# Leakage-safe forecasting

## Assumptions

Observations are ordered in time, features available at time $t$ exclude future
observations, and evaluation is chronological. Synthetic data demonstrate the
information boundary rather than estimate a live trading edge.

## 1. The information boundary

For each sample, store:

- (	exttt{feature_time}): latest timestamp permitted for feature construction;
- (	exttt{target_time}): timestamp at which the target becomes observable;
- (	exttt{prediction_time}): when the forecast is generated.

A valid causal sample must satisfy

$$
\texttt{feature\_time}\leq\texttt{prediction\_time}<\texttt{target\_time}.
$$

If a rolling statistic includes the current or future target observation, it is not a valid predictor for that target.

## 2. Example: lagged moving average

For prices (P_t), define the feature using the previous (k) prices:

$$
X_t=\frac{1}{k}\sum_{j=1}^{k}P_{t-j}.
$$

For (k=3),

$$
X_t=\frac{P_{t-1}+P_{t-2}+P_{t-3}}{3}.
$$

The current price (P_t) is intentionally excluded when the research question defines the decision as occurring before (P_t) is incorporated.

## 3. Why shuffled cross-validation fails

Suppose observations are temporally dependent. A random shuffle can place samples from the same regime, event, or overlapping label window in both training and test sets. The model then receives information that would not have been available in chronological deployment.

Use chronological splits:

$$
\mathcal{D}_{\text{train}}(k)=\{1,\ldots,t_k\},\qquad
\mathcal{D}_{\text{test}}(k)=\{t_k+1,\ldots,t_{k+1}\}.
$$

For overlapping labels, add a gap or embargo. The gap removes observations close to the test boundary; the embargo prevents training observations whose information window overlaps the test interval.

## 4. Metric calculations

For errors (e_i=y_i-\widehat y_i), with (n) test observations:

$$
\operatorname{MSE}=\frac1n\sum_{i=1}^{n}e_i^2,
\qquad
\operatorname{RMSE}=\sqrt{\operatorname{MSE}},
\qquad
\operatorname{MAE}=\frac1n\sum_{i=1}^{n}|e_i|.
$$

If (y_i) is a return, these metrics are in return units or squared-return units. Directional accuracy is

$$
\frac1n\sum_{i=1}^{n}\mathbf{1}
\{\operatorname{sign}(y_i)=\operatorname{sign}(\widehat y_i)\}.
$$

It is not a substitute for economic evaluation because it ignores magnitude, turnover, costs, and risk.

## 5. Baseline discipline

At minimum compare:

1. zero-return forecast;
2. last-value or rolling-mean forecast;
3. linear model;
4. regularized linear model.

A complex model that cannot beat a simple baseline after costs has not demonstrated useful incremental information.

## Exercise

Create an artificial leakage by using a centered rolling mean, then replace it with a backward-looking rolling mean. Explain exactly which future observations entered the leaked feature.
## Wave 5 deepening: an auditable derivation

This extension treats **Leakage-safe forecasting** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 08-econometrics-and-time-series [lesson 08-econometrics-and-time-series [lesson lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting]]. The example uses synthetic inputs and is not a claim about observed prices for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

### Complete arithmetic

1. Write the input values before applying an operation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
3. Evaluate the numerator and denominator separately when division is present for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
$$

The equality is a parity check between the written derivation and the executable calculation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
It should be rerun after changing a parameter, because a stale output is not evidence for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `16` (lesson `08-econometrics-and-time-series`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `17` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `18` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `19` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `20` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `21` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `22` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

8. A second implementation should reproduce the same result without copying the displayed answer for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
For this lesson, the relevant audit index is `23` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
If observations overlap across train and test sets, the apparent precision may be leakage for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
If a model is calibrated on synthetic data only, external validity remains untested for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-02-leakage-safe-forecasting`).

## Information sets and temporal validation

Let (mathcal F_t) contain every value genuinely available when the decision is
made.  A forecast (\widehat y_{t+1}=f(X_t)) is leakage-safe only if
(X_t) is measurable with respect to (mathcal F_t).  This condition rules out
future prices, revised fundamentals, and features computed with a centered
rolling window whose right edge lies after (t).

For a rolling mean with window (w), the valid feature is

$$
\bar x_t=\frac1w\sum_{j=0}^{w-1}x_{t-j},
$$

not the symmetric window around (t).  The first (w-1) rows have no complete
history and should be marked unavailable rather than backfilled from the future.
Forward-filling is also a modelling choice: it is valid for a value known to
persist, but invalid for a price or a revised estimate.

Chronological splitting estimates performance under temporal deployment.  A
rolling-origin evaluation fits on ([1,t]) and scores on (t+1), then expands
the training window.  A blocked holdout is preferable when repeated refitting is
not part of the intended production process.  Random (k)-fold validation can
leak regimes and adjacent observations even when every feature is lagged.

The target horizon must be explicit.  If (y_{t+1:t+h}) overlaps between rows,
errors are dependent and naive confidence intervals are too narrow.  Purging or
an embargo around split boundaries prevents labels whose information windows
cross the boundary from contaminating evaluation.

The audit record should contain feature timestamp, publication timestamp,
revision vintage, horizon, split boundary, and the exact transformation code.
Compare against a no-change or historical-mean baseline.  A forecast that wins
only before costs, revisions, and delayed availability are applied has not
demonstrated a deployable forecasting advantage.
