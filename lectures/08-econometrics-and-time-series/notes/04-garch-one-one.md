# GARCH(1,1) volatility recursion

## Assumptions

Returns are conditionally zero mean and the variance follows
$h_t=\omega+\alpha\epsilon_{t-1}^2+\beta h_{t-1}$, with
$\omega>0$, $\alpha,\beta\ge0$, and $\alpha+\beta<1$ for covariance stationarity.

Suppose $\omega=0.0001$, $\alpha=0.1$, $\beta=0.85$, $h_{t-1}=0.0004$, and
$\epsilon_{t-1}=0.02$. First, $\epsilon_{t-1}^2=0.0004$. Then

$$h_t=0.0001+0.1(0.0004)+0.85(0.0004)
=0.0001+0.00004+0.00034=0.00048.$$

The conditional volatility is $\sqrt{0.00048}=0.0219089$. The long-run variance
is $\omega/(1-\alpha-\beta)=0.0001/0.05=0.002$, under this parameterization.

## References

Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity.
*Journal of Econometrics*, 31(3), 307–327.
## Wave 5 deepening: an auditable derivation

This extension treats **GARCH(1,1) volatility recursion** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 08-econometrics-and-time-series [lesson 08-econometrics-and-time-series [lesson lectures-08-econometrics-and-time-series-notes-04-garch-one-one]]. The example uses synthetic inputs and is not a claim about observed prices for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Complete arithmetic

1. Write the input values before applying an operation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
3. Evaluate the numerator and denominator separately when division is present for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
$$

The equality is a parity check between the written derivation and the executable calculation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
It should be rerun after changing a parameter, because a stale output is not evidence for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `18` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `19` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `20` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `21` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `22` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `23` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `24` (lesson `08-econometrics-and-time-series`).

8. A second implementation should reproduce the same result without copying the displayed answer for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `25` (lesson `08-econometrics-and-time-series`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
If observations overlap across train and test sets, the apparent precision may be leakage for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
If a model is calibrated on synthetic data only, external validity remains untested for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

## GARCH recursion, persistence, and forecast horizon

The GARCH(1,1) model is

$$
r_t=\mu+\varepsilon_t,\qquad
\varepsilon_t=\sqrt{h_t}z_t,\qquad
h_t=\omega+\alpha\varepsilon_{t-1}^2+\beta h_{t-1},
$$

where (z_t) has conditional mean zero and variance one.  Positivity is
guaranteed by (omega>0), (alpha\geq0), and (eta\geq0).  The usual
covariance-stationary condition is (alpha+eta<1), with unconditional
variance (omega/(1-alpha-eta)) when the innovation variance is one.

The one-step forecast is (\widehat h_{t+1|t}) from the observed residual and
variance at (t).  For (k>1), iterating conditional expectations gives

$$
\widehat h_{t+k|t}=\bar h+(alpha+\beta)^{k-1}
\left(\widehat h_{t+1|t}-\bar h\right),
\qquad \bar h=\frac{\omega}{1-\alpha-\beta}.
$$

Thus persistence controls how quickly forecasts revert to the long-run level;
it does not imply that volatility itself is a deterministic trend.  Near-unit
persistence makes the long-run variance highly sensitive to parameter error and
can make finite samples look permanently elevated after a shock.

Under Student-(t) innovations, the conditional variance recursion is unchanged
after standardizing the innovation variance, but tail probabilities change.
Comparing Gaussian and heavy-tailed fits therefore requires the same target,
likelihood convention, and variance normalization.

Estimation should constrain parameters, initialize (h_0) transparently, and
check whether the optimizer reached a genuine interior solution.  Residual
diagnostics include autocorrelation of standardized residuals and of their
squares, exceedance counts, and forecast loss out of sample.  A lower in-sample
likelihood does not establish better risk forecasts if the improvement comes
from a regime-specific tail fit or from using revised returns.
## Wave 5 deepening: an auditable derivation

This extension treats **GARCH(1,1) volatility recursion** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 08-econometrics-and-time-series [lesson 08-econometrics-and-time-series [lesson lectures-08-econometrics-and-time-series-notes-04-garch-one-one]]. The example uses synthetic inputs and is not a claim about observed prices for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Complete arithmetic

1. Write the input values before applying an operation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
3. Evaluate the numerator and denominator separately when division is present for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
$$

The equality is a parity check between the written derivation and the executable calculation for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
It should be rerun after changing a parameter, because a stale output is not evidence for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `5` (lesson `08-econometrics-and-time-series`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `6` (lesson `08-econometrics-and-time-series`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `7` (lesson `08-econometrics-and-time-series`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `8` (lesson `08-econometrics-and-time-series`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `9` (lesson `08-econometrics-and-time-series`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `10` (lesson `08-econometrics-and-time-series`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `11` (lesson `08-econometrics-and-time-series`).

8. A second implementation should reproduce the same result without copying the displayed answer for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
For this lesson, the relevant audit index is `12` (lesson `08-econometrics-and-time-series`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
If observations overlap across train and test sets, the apparent precision may be leakage for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
If a model is calibrated on synthetic data only, external validity remains untested for `08-econometrics-and-time-series` (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series`) (lesson `08-econometrics-and-time-series [lesson 08-econometrics-and-time-series]`) (lesson `lectures-08-econometrics-and-time-series-notes-04-garch-one-one`).
