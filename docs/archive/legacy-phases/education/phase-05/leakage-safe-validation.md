# Phase 5 — Leakage-safe time-series validation

## Purpose and scope

This note explains how to evaluate a forecasting or signal estimator when observations are ordered in time. It is an educational specification, not evidence that any particular signal has predictive power. The central rule is that the information set used at decision time (t) may contain only observations that were available by (t), while the realized target may occur after (t).

The Phase 5 implementation already provides chronological and purged split helpers in `src/quantxyz/forecasting/validation.py`. This document supplies the mathematical contract that those helpers must satisfy.

## 1. Define the information set before splitting

Let (P_t) be the price observed at timestamp (t), and let (\mathcal F_t) denote all information available at that timestamp. For a horizon (h), a simple log-return target is

$$
y_t^{(h)} = \log(P_{t+h}) - \log(P_t).
$$

The feature vector must be measurable with respect to (\mathcal F_t):

$$
X_t = f(\mathcal F_t),
\qquad \text{not } f(\mathcal F_{t+1}), f(\mathcal F_{t+h}), \text{ or a revised future dataset}.
$$

For example, a five-period moving average available at (t) is

$$
\operatorname{MA}_t = \frac{1}{5}\sum_{j=0}^{4}P_{t-j}.
$$

If the feature is computed from a daily bar, the timestamp convention must state whether the bar is known at its close or only at the next session open. A correct formula with an incorrect timestamp convention is still leakage.

## 2. Why ordinary shuffled cross-validation is invalid

Randomly assigning timestamps to folds can place observations from the future in the training set while evaluating an earlier observation. This violates the temporal ordering required for a forecast and can also make overlapping labels appear independent.

For a label at time (t) with horizon (h), define its label interval as

$$
I_t = [t, t+h].
$$

Two labels overlap when (I_t\cap I_s\neq\varnothing). If a training label overlaps the test interval, the training sample contains information about part of the test outcome. The safe split condition is therefore

$$
\max_{t\in\text{train}}(t+h) < \min_{s\in\text{test}}s.
$$

This is a data-design condition, not a claim that markets are independent or identically distributed.

## 3. Expanding, rolling, purged, and embargoed splits

### Expanding-window split

The training window grows as time advances:

$$
\text{train}_k=[t_0, a_k], \qquad \text{test}_k=[b_k,c_k], \qquad a_k<b_k.
$$

This is appropriate when older observations remain relevant and the estimator is refit with all historical data.

### Rolling-window split

The training window has fixed length (L):

$$
\text{train}_k=[a_k-L+1,a_k].
$$

This is appropriate when structural change makes distant history less representative, but it increases estimator variance by using fewer observations.

### Purging

Given a test interval ([b_k,c_k]), remove every training observation whose label interval intersects it:

$$
\text{keep }t\text{ only if }[t,t+h]\cap[b_k,c_k]=\varnothing.
$$

This is required for overlapping forward-return labels, event labels, and any target whose outcome window extends beyond its feature timestamp.

### Embargo

After the test interval, exclude a further interval of length (g) before the next training region is allowed. Embargo is useful when nearby observations remain dependent for operational or market-microstructure reasons. It is not a substitute for purging: purging handles label overlap; embargo handles residual proximity dependence.

## 4. Worked index example

Suppose observations are indexed (1,\ldots,10), and the target is a two-step forward return:

$$
y_t=\log(P_{t+2}/P_t).
$$

Take training feature timestamps (\{1,2,3,4,5\}). The last training label ends at timestamp (7), because (5+h=7). A test set starting at timestamp (8) is safe:

$$
7 < 8.
$$

If the test set started at (7), the label from (t=5) would overlap the test boundary. It must be purged. In an index-based implementation, a conservative gap of at least (h) raw observations between the final training feature and the first test feature enforces this boundary, subject to the exact timestamp and endpoint convention.

The example does not prove that the estimator generalizes. It only demonstrates that the test target was not part of a training label interval.

## 5. Estimator targets and their loss functions

The target must match the decision the model will support.

| Decision | Target | Typical loss | Required interpretation |
| --- | --- | --- | --- |
| Forecast return | (y_t^{(h)}) | MSE or MAE | Error is measured in return units |
| Forecast direction | (1[y_t^{(h)}>0]) | Log loss or Brier score | Probability must be calibrated, not merely ranked |
| Forecast a quantile | (q_\alpha(y_t^{(h)}\mid X_t)) | Pinball loss | The (alpha)-quantile is not the conditional mean |
| Forecast volatility | (\sqrt{E[(y_t-\mu_t)^2\mid X_t]}) | QLIKE or squared volatility error | Units are return standard deviation |
| Cross-sectional ranking | Relative future return | Rank correlation or top-bottom spread | Requires explicit universe and rebalance rules |

For a point forecast (\hat y_t), the squared error is

$$
\operatorname{MSE}=\frac{1}{n}\sum_{t=1}^n(y_t-\hat y_t)^2.
$$

For a quantile forecast (\hat q_{\alpha,t}), pinball loss is

$$
L_\alpha(u)=u(\alpha-1[u<0]),\qquad u=y_t-\hat q_{\alpha,t}.
$$

With (\alpha=0.90), an underprediction of a large positive outcome is penalized more heavily than an overprediction of the same magnitude. This is appropriate only if the 90th conditional quantile is the intended object.

## 6. Minimal validation protocol

1. Freeze the timestamp, timezone, frequency, universe, and point-in-time data policy.
2. Construct each (X_t) using only data available at (t).
3. Define the target horizon and label interval before selecting split boundaries.
4. Choose expanding or rolling training windows from the research question, not from the best observed score.
5. Purge overlapping labels and document any embargo.
6. Fit preprocessing, feature selection, and hyperparameter selection inside each training fold only.
7. Record fold-level losses, sample counts, and boundaries; never report only the pooled score.
8. Keep a final untouched chronological evaluation period.
9. Report uncertainty and failure modes. A lower error is not automatically an economically useful result.

## Failure modes and competence check

Common failures include using revised fundamentals, normalizing with full-sample statistics, shifting targets in the wrong direction, mixing assets that were not tradable at the same time, and tuning against the final test period. A useful check is to construct a toy series with (h=2), enumerate every train/test timestamp, and verify mechanically that no retained training label interval intersects a test interval.

## References and further study

- scikit-learn, `TimeSeriesSplit` documentation: <https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html>
- statsmodels, pseudo-out-of-sample forecasting and time-series cross-validation: <https://www.statsmodels.org/devel/examples/notebooks/generated/statespace_forecasting.html>
- MIT OpenCourseWare, *Analytics of Finance* syllabus: <https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/pages/syllabus/>
- MIT OpenCourseWare, *Topics in Mathematics with Applications in Finance* lecture notes: <https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/lecture-notes/>
