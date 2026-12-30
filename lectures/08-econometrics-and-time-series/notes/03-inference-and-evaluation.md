# Inference, uncertainty, and evaluation

## 1. Estimation versus prediction

An estimator $\widehat\theta$ summarizes a sample. A forecast $\widehat y_{t+h}$ is an action-oriented prediction. Their uncertainties differ:

- parameter uncertainty concerns $\widehat\theta$;
- forecast uncertainty also includes future shock uncertainty;
- economic uncertainty includes costs, liquidity, and regime changes.

Do not present a point estimate as if it were a guaranteed value.

## 2. Fold-level evaluation

For fold (k), compute the metric only on that fold:

$$
\operatorname{MSE}_k=\frac{1}{n_k}\sum_{i\in k}
(y_i-\widehat y_i)^2.
$$

Report the vector ((\operatorname{MSE}_1,\ldots,\operatorname{MSE}_K)), not just a pooled average. Fold dispersion reveals regime sensitivity.

## 3. Bootstrap caution

The iid bootstrap resamples individual observations. For dependent time series, this can destroy serial structure. Alternatives include block bootstrap and stationary bootstrap. The choice must match the dependence assumptions.

A percentile interval is formed by the empirical quantiles of bootstrap estimates:

$$
[Q_{\alpha/2}(\widehat\theta^*),Q_{1-\alpha/2}(\widehat\theta^*)].
$$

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

$$
R^{\text{net}}_{t+1}=w_tR_{t+1}-c_t,
$$

where (c_t\ge0) includes fees, spread crossing, slippage, funding, and other costs in return units. If (w_t) is dimensionless exposure, (R^{\text{net}}) is dimensionless.

A study should report turnover, drawdown, tail loss, capacity assumptions, and sensitivity to costs. Statistical significance alone does not establish investability.
## Wave 5 deepening: an auditable derivation

This extension treats **Inference, uncertainty, and evaluation** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 08-econometrics-and-time-series [lesson 08-econometrics-and-time-series [lesson lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation]]. The example uses synthetic inputs and is not a claim about observed prices for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

### Complete arithmetic

1. Write the input values before applying an operation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
3. Evaluate the numerator and denominator separately when division is present for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
$$

The equality is a parity check between the written derivation and the executable calculation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
It should be rerun after changing a parameter, because a stale output is not evidence for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `17` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `18` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `19` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `20` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `21` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `22` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `23` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

8. A second implementation should reproduce the same result without copying the displayed answer for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
For this lesson, the relevant audit index is `24` (lesson `08-econometrics-and-time-series`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
If observations overlap across train and test sets, the apparent precision may be leakage for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
If a model is calibrated on synthetic data only, external validity remains untested for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-03-inference-and-evaluation`).

## Dependence-aware inference and honest evaluation

For a forecast error series (e_t=y_t-\widehat y_t), the sample mean error is
not enough to establish superiority.  A loss differential
(d_t=L(e_{A,t})-L(e_{B,t})) compares two forecasts under a declared loss
function.  Under serial dependence, the variance of its sample mean contains
autocovariances:

$$
\operatorname{Var}(\bar d)\approx\frac1T
\left(\gamma_0+2\sum_{h=1}^{H}w_h\gamma_h\right),
$$

where (w_h) is a kernel weight and (H) is a truncation lag.  The iid standard
error is therefore generally invalid for overlapping financial horizons.

Diebold--Mariano-style testing uses the loss differential, but its small-sample
behavior depends on horizon, dependence, and the chosen loss.  A p-value is not
an economic effect size and does not adjust automatically for the number of
models or feature sets searched.  Report the mean differential, uncertainty
interval, sample size, horizon, and multiple-testing procedure together.

For a volatility forecast, squared-error loss emphasizes large shocks, while
QLIKE is more stable under scale changes and is tied to a likelihood argument
under particular assumptions.  The loss must match the decision objective; a
model can be best under MSE and worse under tail-risk loss without contradiction.

Evaluation should be nested when tuning choices are made.  The outer test block
is touched once, after transformations and hyperparameters are frozen.  For
time series, every inner split must also respect chronology.  Confidence
intervals can be obtained with a moving-block bootstrap, but the block length
must preserve the dependence relevant to the estimand.

Calibration diagnostics complete the picture: inspect residual autocorrelation,
conditional bias by forecast magnitude, stability across regimes, and the
distribution of drawdowns after costs.  A statistically significant gain that
vanishes under a nearby split, realistic latency, or a simple baseline is
evidence of fragility, not a production result.
The final report should preserve the forecast vintages and the untouched outer
test block so that the evaluation can be independently reproduced.
