# Phase 5 — Estimator targets, calibration, and inference

## Learning objective

An estimator is defined by its target, information set, loss, and uncertainty statement. This note turns those choices into a reproducible specification. It does not claim that any estimator is profitable or statistically significant on live data.

## 1. Target construction

Let (P_t) be a price and (h\geq1) the forecast horizon. The forward log-return is

\[
y_t^{(h)}=\log(P_{t+h})-\log(P_t).
\]

For a directional decision, define

\[
d_t^{(h)}=1[y_t^{(h)}>0].
\]

For volatility, a simple realized variance target over (h) one-period returns (r_{t+1},\ldots,r_{t+h}) is

\[
v_t^{(h)}=\sum_{j=1}^h(r_{t+j}-\bar r_t)^2,
\qquad
\bar r_t=\frac1h\sum_{j=1}^h r_{t+j}.
\]

Notice that (v_t^{(h)}) is a future target. It must never enter a feature calculation for timestamp (t).

## 2. Numeric target example

Suppose (P_t=100) and (P_{t+2}=103). Then

\[
y_t^{(2)}=\log(103/100)=\log(1.03)\approx0.029559,
\]

or approximately (2.956\%) as a continuously compounded return. The simple return is (103/100-1=3\%). These are different units and must not be mixed in a loss function or a portfolio conversion.

If the model forecasts (\hat y_t=0.020000), the point error is

\[
e_t=y_t-\hat y_t\approx0.009559,
\qquad e_t^2\approx0.00009137.
\]

This is one observation, not a performance result. A sample-level MSE requires the same calculation across a pre-specified out-of-sample set.

## 3. Calibration versus discrimination

For a binary forecast (p_t=\Pr(d_t=1\mid X_t)), log loss is

\[
\ell_t=-d_t\log(p_t)-(1-d_t)\log(1-p_t).
\]

If (d_t=1) and (p_t=0.8), then (\ell_t=-\log(0.8)\approx0.2231). If the same event receives (p_t=0.6), the loss is (0.5108). A higher probability is rewarded only when the event occurs; overconfident wrong forecasts are heavily penalized.

Calibration asks whether events assigned probability (p) occur at frequency approximately (p). Discrimination asks whether higher probabilities are assigned to more positive outcomes. A rank metric can improve while probabilities remain poorly calibrated, so both questions must be recorded separately.

## 4. Quantile forecasts

For a conditional quantile (q_\alpha(X_t)), define (u_t=y_t-q_\alpha(X_t)). The pinball loss is

\[
L_\alpha(u_t)=
\begin{cases}
\alpha u_t,&u_t\geq0,\\
(\alpha-1)u_t,&u_t<0.
\end{cases}
\]

For (\alpha=0.90), if (y_t=0.04) and the forecast is (0.02), then (u=0.02) and (L=0.90(0.02)=0.018). If (y_t=0.00), then (u=-0.02) and (L=(0.90-1)(-0.02)=0.002). The asymmetric penalty encodes the quantile objective; it is not an arbitrary preference for higher returns.

## 5. Fold-level inference

Let (\ell_{k,t}) be the loss for observation (t) in chronological fold (k). Store

\[
\bar\ell_k=\frac{1}{n_k}\sum_{t\in k}\ell_{k,t},
\qquad
\Delta_k=\bar\ell_{k,\text{model}}-\bar\ell_{k,\text{baseline}}.
\]

The baseline must be defined before inspecting the results; examples include a historical mean, last observation carried forward, or a constant-volatility forecast. Fold dispersion is itself evidence about regime sensitivity. A confidence interval must respect temporal dependence; an IID standard error applied blindly to autocorrelated losses is not justified.

## 6. Research checklist

- State whether the target is simple return, log-return, direction, quantile, volatility, or another quantity.
- State the horizon and the exact timestamp at which the prediction is made.
- State the units and any annualization convention.
- Fit transformations and model selection inside each training fold.
- Compare against a pre-specified baseline.
- Report fold-level losses, not just a single aggregate.
- Use uncertainty methods compatible with dependence, such as a documented block bootstrap when appropriate.
- Treat statistical predictability and economic value as different hypotheses; transaction costs and constraints belong to the latter.

## Competence check

Given (P_t=250), (P_{t+1}=252), and (P_{t+2}=249), compute the two-step log-return, its simple-return counterpart, and the squared error of a forecast (\hat y=0). Then state whether a feature computed from (P_{t+2}) could be used at time (t). The correct answer must distinguish target construction from feature availability.

## References

- MIT OpenCourseWare, *Analytics of Finance* syllabus and topics: <https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/pages/syllabus/>
- MIT OpenCourseWare, *Analytics of Finance* lecture notes: <https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/pages/lecture-notes/>
- statsmodels, forecasting and pseudo-out-of-sample evaluation: <https://www.statsmodels.org/devel/examples/notebooks/generated/statespace_forecasting.html>
