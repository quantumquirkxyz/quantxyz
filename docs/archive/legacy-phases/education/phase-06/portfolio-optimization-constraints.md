# Phase 6 — Portfolio optimization and constraints

## Objective

Portfolio construction converts forecasts into positions subject to explicit risk, trading, and governance constraints. An optimizer is not a source of alpha by itself: it reallocates the assumptions supplied to it. Every objective and constraint must therefore be recorded with units, estimation date, and feasible-set rationale.

## 1. Mean–variance formulation

For (n) assets, let (w\in\mathbb R^n) be portfolio weights, (\mu) expected arithmetic returns over the decision horizon, and (\Sigma) the covariance matrix for the same horizon. A common quadratic program is

\[
\min_w \frac{\gamma}{2}w^\top\Sigma w-\mu^\top w
\]

subject to

\[
\mathbf1^\top w=1,
\qquad
l_i\leq w_i\leq u_i,
\qquad
A w\leq b.
\]

Here (\gamma>0) is risk aversion. The covariance term has units of return squared; the return term has units of return. The numerical scale of (\gamma) is meaningful only relative to the return and covariance horizon.

Possible constraints include long-only weights (w_i\geq0), position caps, sector or factor neutrality, turnover limits, leverage limits, and a cash allocation. A constraint should express a real trading, risk, or governance requirement—not merely improve an observed backtest.

## 2. Worked two-asset minimum-variance example

Ignore expected returns and minimize variance for two assets:

\[
\Sigma=\begin{bmatrix}0.04&0.01\\0.01&0.09\end{bmatrix},
\qquad w_1+w_2=1.
\]

Let (w_2=1-w_1). Then

\[
\begin{aligned}
\sigma_p^2(w_1)
&=0.04w_1^2+2(0.01)w_1(1-w_1)+0.09(1-w_1)^2\\
&=0.11w_1^2-0.16w_1+0.09.
\end{aligned}
\]

Differentiate and set the derivative to zero:

\[
\frac{d\sigma_p^2}{dw_1}=0.22w_1-0.16=0
\quad\Rightarrow\quad
w_1=0.72727,\; w_2=0.27273.
\]

Substitution gives

\[
\sigma_p^2\approx0.031818,
\qquad
\sigma_p\approx\sqrt{0.031818}=0.17838.
\]

The square root is the standard deviation in the same return horizon as the covariance inputs. Annualizing it would require a stated frequency assumption; it must not be multiplied by an arbitrary constant.

## 3. Effect of a position cap

Suppose governance imposes (w_1\leq0.60). The unconstrained solution violates the cap, so the constrained optimum for this convex two-asset problem lies at (w_1=0.60,w_2=0.40). Its variance is

\[
0.04(0.60)^2+2(0.01)(0.60)(0.40)+0.09(0.40)^2
=0.0336,
\]

and its standard deviation is (\sqrt{0.0336}\approx0.18330). The constraint raises model-implied variance in this example, but may still be correct because concentration, liquidity, or mandate risk is not captured by the covariance objective.

## 4. Estimation and feasibility checks

Before solving, verify:

1. (\Sigma) is symmetric and positive semidefinite, or apply a documented estimator/shrinkage method.
2. Expected returns and covariance use the same asset universe, currency, horizon, and timestamp.
3. Missing observations and stale prices are handled explicitly.
4. The feasible set is non-empty; for example, lower and upper bounds must permit (\mathbf1^\top w=1).
5. Turnover is computed against current holdings (w^{\text{old}}), not against zero by accident.
6. Costs, borrow, leverage, and market-impact assumptions are separate terms with explicit units.

A turnover constraint can be written as

\[
\|w-w^{\text{old}}\|_1\leq\tau.
\]

If (w^{\text{old}}=(0.50,0.50)) and the candidate is ((0.60,0.40)), turnover is 

\[
|0.60-0.50|+|0.40-0.50|=0.20.
\]

Whether that means 20% one-way turnover or 10% traded notional depends on the repository convention; the convention must be declared rather than inferred.

## 5. Research limitations

Covariance matrices are estimated, not known. Optimization can amplify small estimation errors, especially when assets are highly correlated or the sample is short. A stable-looking weight vector is not evidence that the covariance estimate is correct. Sensitivity analysis should perturb expected returns, covariance, constraints, and costs and report how weights and risk change.

## Competence check

For the covariance matrix above, verify the derivative calculation, then test whether (w=(0.8,0.2)) satisfies the 60% cap. Compute its variance and compare it with the constrained candidate. Explain why the lower variance alone does not determine whether the portfolio is acceptable.

## References

- MIT OpenCourseWare, *Topics in Mathematics with Applications in Finance* lecture notes, including portfolio theory and factor modeling: <https://ocw.mit.edu/courses/18-s096-topics-in-mathematics-with-applications-in-finance-fall-2013/pages/lecture-notes/>
- MIT OpenCourseWare, *Analytics of Finance* syllabus: <https://ocw.mit.edu/courses/15-450-analytics-of-finance-fall-2010/pages/syllabus/>
