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
## Wave 5 deepening: an auditable derivation

This extension treats **Data-generating processes and financial targets** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 08-econometrics-and-time-series [lesson 08-econometrics-and-time-series [lesson lectures-08-econometrics-and-time-series-notes-01-data-generating-processes]]. The example uses synthetic inputs and is not a claim about observed prices for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

### Complete arithmetic

1. Write the input values before applying an operation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
3. Evaluate the numerator and denominator separately when division is present for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
$$

The equality is a parity check between the written derivation and the executable calculation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
It should be rerun after changing a parameter, because a stale output is not evidence for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `15` (lesson `08-econometrics-and-time-series`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `16` (lesson `08-econometrics-and-time-series`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `17` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `18` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `19` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `20` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `21` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

8. A second implementation should reproduce the same result without copying the displayed answer for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
For this lesson, the relevant audit index is `22` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
If observations overlap across train and test sets, the apparent precision may be leakage for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
If a model is calibrated on synthetic data only, external validity remains untested for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-01-data-generating-processes`).

## From a DGP to an estimand

A data-generating process specifies the joint law of observations, not merely a
regression equation.  For a weakly stationary process ({Y_t}), the mean is
constant and the autocovariance (gamma(h)=\operatorname{Cov}(Y_t,Y_{t-h}))
depends on the lag (h), not on calendar time.  These assumptions concern the
population law; a finite sample can look nonstationary by chance.

Consider (Y_t=\mu+\phi(Y_{t-1}-\mu)+\varepsilon_t), with independent shocks
having mean zero and variance (sigma^2).  Iterating gives

$$
Y_t-\mu=\phi^k(Y_{t-k}-\mu)+\sum_{j=0}^{k-1}\phi^j\varepsilon_{t-j}.
$$

When (|\phi|<1), the initial condition decays and the unconditional variance
is (sigma^2/(1-\phi^2)).  When (|\phi|\geq1), that stationary variance is
not available under the same innovation assumptions, so applying stationary
standard errors is a model error rather than a small-sample adjustment.

The estimand must be named before estimation.  A conditional mean forecast,
(\mathbb E[Y_{t+1}\mid\mathcal F_t]), differs from a conditional quantile or
from a volatility forecast.  The loss function determines which target is being
estimated: squared loss targets the mean, absolute loss targets a median, and
pinball loss targets a chosen quantile.

Identification also requires an information set.  If a macro variable is revised
after the forecast timestamp, its final-vintage value is not part of
(\mathcal F_t).  Missing observations, asynchronous timestamps, and corporate
actions alter the observed DGP and must be represented in the data contract.

Useful diagnostics compare residual moments with the implications of the stated
DGP: mean zero, serial independence where assumed, stable variance where
assumed, and no unexplained deterministic trend.  Rejection does not prove a
particular alternative, but it falsifies the unqualified use of the original
model and motivates a pre-specified robustness branch.
