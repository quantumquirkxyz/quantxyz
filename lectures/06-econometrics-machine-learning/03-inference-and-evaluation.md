# Inference, uncertainty, and evaluation

## 1. Estimation versus prediction

An estimator \(\widehat\theta\) summarizes a sample. A forecast \(\widehat y_{t+h}\) is an action-oriented prediction. Their uncertainties differ:

- parameter uncertainty concerns \(\widehat\theta\);
- forecast uncertainty also includes future shock uncertainty;
- economic uncertainty includes costs, liquidity, and regime changes.

Do not present a point estimate as if it were a guaranteed value.

## 2. Fold-level evaluation

For fold (k), compute the metric only on that fold:

\[
\operatorname{MSE}_k=\frac{1}{n_k}\sum_{i\in k}
(y_i-\widehat y_i)^2.
\]

Report the vector ((\operatorname{MSE}_1,\ldots,\operatorname{MSE}_K)), not just a pooled average. Fold dispersion reveals regime sensitivity.

## 3. Bootstrap caution

The iid bootstrap resamples individual observations. For dependent time series, this can destroy serial structure. Alternatives include block bootstrap and stationary bootstrap. The choice must match the dependence assumptions.

A percentile interval is formed by the empirical quantiles of bootstrap estimates:

\[
[Q_{\alpha/2}(\widehat\theta^*),Q_{1-\alpha/2}(\widehat\theta^*)].
\]

Coverage is an empirical property of a simulation under a chosen data-generating process; it is not automatic in real data.

## 4. Multiple testing

If (m) hypotheses are searched, a nominal (p)-value threshold applied repeatedly no longer controls the probability of at least one false discovery. Research logs should record:

- hypotheses attempted;
- features and hyperparameters tested;
- failed experiments;
- selection rule;
- untouched final test set.

The final test set must not become another tuning set.

## 5. Economic evaluation

For a position (w_t) held over (t	o t+1), a simple net return is

\[
R^{\text{net}}_{t+1}=w_tR_{t+1}-c_t,
\]

where (c_t\ge0) includes fees, spread crossing, slippage, funding, and other costs in return units. If (w_t) is dimensionless exposure, (R^{\text{net}}) is dimensionless.

A study should report turnover, drawdown, tail loss, capacity assumptions, and sensitivity to costs. Statistical significance alone does not establish investability.
