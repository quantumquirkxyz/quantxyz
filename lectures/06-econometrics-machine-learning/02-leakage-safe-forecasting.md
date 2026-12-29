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

\[
\texttt{feature\_time}\leq\texttt{prediction\_time}<\texttt{target\_time}.
\]

If a rolling statistic includes the current or future target observation, it is not a valid predictor for that target.

## 2. Example: lagged moving average

For prices (P_t), define the feature using the previous (k) prices:

\[
X_t=\frac{1}{k}\sum_{j=1}^{k}P_{t-j}.
\]

For (k=3),

\[
X_t=\frac{P_{t-1}+P_{t-2}+P_{t-3}}{3}.
\]

The current price (P_t) is intentionally excluded when the research question defines the decision as occurring before (P_t) is incorporated.

## 3. Why shuffled cross-validation fails

Suppose observations are temporally dependent. A random shuffle can place samples from the same regime, event, or overlapping label window in both training and test sets. The model then receives information that would not have been available in chronological deployment.

Use chronological splits:

\[
\mathcal{D}_{\text{train}}(k)=\{1,\ldots,t_k\},\qquad
\mathcal{D}_{\text{test}}(k)=\{t_k+1,\ldots,t_{k+1}\}.
\]

For overlapping labels, add a gap or embargo. The gap removes observations close to the test boundary; the embargo prevents training observations whose information window overlaps the test interval.

## 4. Metric calculations

For errors (e_i=y_i-\widehat y_i), with (n) test observations:

\[
\operatorname{MSE}=\frac1n\sum_{i=1}^{n}e_i^2,
\qquad
\operatorname{RMSE}=\sqrt{\operatorname{MSE}},
\qquad
\operatorname{MAE}=\frac1n\sum_{i=1}^{n}|e_i|.
\]

If (y_i) is a return, these metrics are in return units or squared-return units. Directional accuracy is

\[
\frac1n\sum_{i=1}^{n}\mathbf{1}
\{\operatorname{sign}(y_i)=\operatorname{sign}(\widehat y_i)\}.
\]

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
