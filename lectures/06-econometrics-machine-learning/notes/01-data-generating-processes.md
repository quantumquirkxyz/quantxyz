# Data-generating processes and financial targets

## 1. Observable, filtration, and target

Let (P_t>0) be the observed price at discrete time (t), measured in currency units per asset. The one-period log return is

$$
r_{t+1} = \log(P_{t+1})-\log(P_t)
       = \log\left(\frac{P_{t+1}}{P_t}\right).
$$

The target (r_{t+1}) is known only after time (t+1). If a decision is made immediately after observing (P_t), a valid feature (X_t) must be available at time (t). Formally, (X_t) must be measurable with respect to the information set (mathcal{F}_t).

A simple forecasting model is

$$
\widehat r_{t+1}=\beta_0+\beta_1X_t+\varepsilon_{t+1},
\qquad
\mathbb{E}[\varepsilon_{t+1}\mid X_t]=0.
$$

This is a modelling assumption, not a theorem about markets.

## 2. Units and transformations

- (P_t): currency/asset.
- (P_{t+1}/P_t): dimensionless gross return.
- (r_{t+1}): dimensionless log return, often reported in basis points after multiplying by (10^4).
- Volatility: dimensionless standard deviation per sampling interval.

For a simple return (R_{t+1}=P_{t+1}/P_t-1), the exact relation is

$$
r_{t+1}=\log(1+R_{t+1}).
$$

For small (R), (\log(1+R)\approx R), but this approximation should not replace the exact definition in code.

## 3. A fully explicit synthetic example

Suppose (P_t=100) and (P_{t+1}=101) currency units per asset.

1. Gross return:
   [
   G=101/100=1.01.
   ]
2. Simple return:
   [
   R=G-1=0.01=1\%.
   ]
3. Log return:
   [
   r=\log(1.01)\approx0.00995033.
   ]
4. Basis points:
   [
   10^4r\approx99.5033\text{ bp}.
   ]

The units and transformation must be recorded in the data manifest.

## 4. Dependence

A weakly stationary process has constant first and second moments under time translation. Financial returns may have weak linear autocorrelation while their squared returns show persistence. Therefore, independence assumptions must be checked rather than inferred from a visually noisy price chart.

Useful diagnostics include:

- sample autocorrelation and partial autocorrelation;
- rolling mean and variance;
- Ljung–Box tests;
- unit-root tests applied to the correct object;
- stability of residuals across time.

A test result is evidence under assumptions, not proof of stationarity.

## Exercise

Construct (r_{t+1}) from five prices by hand. Then explain which prices are available at time (t=3), and why (P_5) cannot be used in a feature for a decision at (t=3).
