# Phase 6 — VaR, expected shortfall, drawdown, and stress testing

## Scope and warning

Risk metrics summarize specified loss distributions; they do not reveal the true distribution automatically. The examples below use small synthetic samples to demonstrate definitions and arithmetic. They are not market estimates, forecasts, or evidence of safety.

## 1. Loss convention

Let (R_p) be a portfolio return over a fixed horizon and define loss (L=-R_p). Positive (L) means a loss. A risk report must state whether it reports a return quantile or a positive loss quantile, because the signs differ.

## 2. Historical VaR with an explicit convention

For confidence level (\alpha), loss VaR is the quantile

\[
\operatorname{VaR}_\alpha(L)=\inf\{\ell:F_L(\ell)\geq\alpha\}.
\]

Consider the sorted synthetic losses, in percentage points,

\[
[1,2,3,4,5,6,7,8,9,20].
\]

Using the nearest-rank empirical convention, the 90% index is

\[
k=\lceil\alpha n\rceil=\lceil0.90\times10\rceil=9,
\]

so (\operatorname{VaR}_{0.90}=9\) percentage points. Other software uses interpolation, so the quantile definition and implementation must be recorded with the result.

## 3. Expected shortfall

Expected shortfall at level (\alpha) is the average loss in the tail beyond the VaR threshold. Under the same finite-sample convention, the tail observations at or beyond the ninth order statistic are (9) and (20), giving

\[
\operatorname{ES}_{0.90}=\frac{9+20}{2}=14.5\text{ percentage points}.
\]

In continuous distributions, ES is often written

\[
\operatorname{ES}_\alpha(L)=E[L\mid L\geq\operatorname{VaR}_\alpha(L)],
\]

but finite samples require a convention for ties and fractional tail mass. ES is not simply “the next larger observation” unless that convention is explicitly chosen.

## 4. Drawdown

Given wealth (W_t), running maximum (M_t=\max_{s\leq t}W_s), and drawdown (D_t=W_t/M_t-1), maximum drawdown is

\[
\operatorname{MDD}=\max_t(-D_t).
\]

For wealth ([100,105,102,110,99]), the running maximum is ([100,105,105,110,110]). Drawdowns are

\[
[0,0,102/105-1,0,99/110-1]
=[0,0,-0.028571,0,-0.10].
\]

Therefore maximum drawdown is (10\%), from the peak of 110 to the final wealth of 99. Drawdown is path-dependent; it cannot be recovered from a variance number alone.

## 5. Deterministic stress test

Let portfolio weights be (w=(0.60,0.40)) and define a scenario return vector (r^{\text{stress}}=(-0.12,-0.08)). The portfolio return is

\[
R_p=w^\top r^{\text{stress}}
=0.60(-0.12)+0.40(-0.08)
=-0.104.
\]

The scenario loss is therefore (10.4\%). If current capital is $1,000,000 and the scenario is applied without leverage or nonlinear repricing, the arithmetic loss is

\[
1{,}000{,}000\times0.104=\$104{,}000.
\]

This is a conditional scenario result, not a probability statement. A derivatives portfolio would require repricing under the scenario; multiplying capital by a linear return may be materially wrong.

## 6. What a complete risk report records

- Horizon, valuation timestamp, currency, and return/loss convention.
- Portfolio positions, leverage, and treatment of cash and derivatives.
- Historical window, sampling frequency, missing-data treatment, and quantile convention.
- VaR confidence level and ES tail-mass convention.
- Drawdown start/peak/trough/recovery definitions.
- Stress scenario rationale, shocked variables, nonlinear repricing method, and omitted risks.
- Estimation uncertainty, model limitations, and breaches of pre-defined limits.

## 7. Failure modes

Historical VaR can understate losses outside the sample and can hide tail severity. ES remains sensitive to tail observations and estimation choices. Correlation can rise in stress, liquidity can disappear, and a linear stress can fail for options or leveraged instruments. Risk metrics should therefore be used together with scenario analysis, exposure decomposition, concentration limits, and liquidity/capacity analysis.

## Competence check

Recompute the 90% nearest-rank VaR and ES above. Then change the last loss from 20% to 50% and explain which metric changes more directly and why. Finally, state what additional information is needed before interpreting the $104,000 stress loss as a decision limit.

## References

- MIT OpenCourseWare, *Topics in Mathematics with Applications in Finance* lecture notes, including VaR and portfolio topics: <https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/lecture-notes/>
- MIT OpenCourseWare, *Analytics of Finance* syllabus: <https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/pages/syllabus/>
