# Expectation, covariance, and bootstrap inference

## 1. Notation

A random variable (X) maps an outcome to a number. For discrete values (x_i) with probabilities (p_i), (p_i\ge0) and (\sum_i p_i=1):
$$
\mathbb{E}[X]=\sum_i x_i p_i.
$$

Given observations (x_1,\ldots,x_n), define
$$
\bar{x}=\frac1n\sum_{i=1}^n x_i,
\qquad
s^2=\frac1{n-1}\sum_{i=1}^n(x_i-\bar{x})^2.
$$
The mean has the same units as (x); variance has squared units.

For (2,4,6):
$$
\bar{x}=\frac{2+4+6}{3}=4,
$$
deviations are (-2,0,2), squared deviations sum to (8), and
$$
s^2=8/(3-1)=4,qquad s=2.
$$

## 2. Covariance and correlation

For paired observations, (a_i=x_i-\bar{x}) and (b_i=y_i-\bar{y}):
$$
s_{xy}=\frac1{n-1}\sum_i a_i b_i,
\qquad
r_{xy}=\frac{s_{xy}}{s_xs_y}.
$$
Covariance has product units; correlation is dimensionless.

For (Z=aX+bY):
$$
Z-\mathbb{E}Z=a(X-\mathbb{E}X)+b(Y-\mathbb{E}Y).
$$
Squaring and taking expectations gives
$$
\boxed{\operatorname{Var}(aX+bY)
=a^2\operatorname{Var}(X)+2ab\operatorname{Cov}(X,Y)+b^2\operatorname{Var}(Y).}
$$

## 3. Bootstrap percentile interval

Given estimator (\hat\theta=T(x_1,\ldots,x_n)), draw (B) samples of size (n) with replacement from the observed data. Compute (\hat\theta^{*(b)}) for each resample. For nominal level (1-\alpha), use
$$
[q_{\alpha/2}(\hat\theta^*),q_{1-\alpha/2}(\hat\theta^*)].
$$
At 95%, (\alpha=0.05), so the endpoints are the empirical 2.5th and 97.5th percentiles.

The interval measures resampling variability under an empirical-distribution approximation. It is not automatically valid for dependent, nonstationary, or heavy-tailed financial data.

```mermaid
flowchart TD
  A["Observed sample"] --> B["Resample with replacement"]
  B --> C["Compute statistic"]
  C --> D["Repeat B times"]
  D --> E["Take empirical quantiles"]
```

## Limitations

Simple bootstrap resampling assumes observations can be treated as exchangeable for the target statistic. Time-series data may require block or model-based bootstrap methods.

See [references.md](../references.md).
