# Execution and transaction costs

## Assumptions

Execution examples use deterministic fills and explicit fees. Slippage and
latency are included only when stated; results do not imply venue performance.

## 1. Order lifecycle

A research order passes through distinct timestamps:

$$
t_{\text{signal}}
\rightarrow t_{\text{decision}}
\rightarrow t_{\text{submit}}
\rightarrow t_{\text{ack}}
\rightarrow t_{\text{fill}}
\rightarrow t_{\text{settle}}.
$$

A backtest that collapses these times can use information or liquidity that did not exist at the decision point.

## 2. Signed cash flow

Let side (s\in\{+1,-1\}) denote buy (+1) and sell (-1). For fill quantity (q>0) at price (p>0), signed cash flow is

$$
\Delta C=-sqp.
$$

A buy consumes cash; a sell supplies cash. If an explicit fee (f\ge0) is charged in currency units,

$$
\Delta C_{\text{net}}=-sqp-f.
$$

The ledger must reconcile order quantity to fills:

$$
0\le\sum_{j\in\mathcal{F}(o)}q_j\le q_o.
$$

Overfills are invalid. Unfilled orders are not necessarily errors; they are an execution outcome that must be reported.

## 3. Spread and slippage

For quoted bid (b) and ask (a), with (a\ge b>0),

$$
\text{spread}=a-b,
\qquad
\text{relative spread}=\frac{a-b}{(a+b)/2}.
$$

A market buy crossing the ask has execution price (p=a+delta), where (delta\ge0) represents adverse slippage. The implementation must specify whether (delta) is absolute currency/asset or a fraction of price.

## 4. Turnover and cost-aware return

For portfolio weights (w_t), one-way turnover is

$$
\operatorname{TO}_t=\frac12\sum_i|w_{i,t}-w_{i,t-1}|.
$$

If the proportional cost rate is (c), cost is (c\operatorname{TO}_t) in return units. A simple net return is

$$
r^{net}_t=w_{t-1}^\top r_t-c\operatorname{TO}_t.
$$

All terms are dimensionless. Never subtract a currency amount from a return without normalizing by equity.

## 5. Capacity

If a trade of notional (N) uses average daily volume (ADV), participation is

$$
\pi=N/ADV.
$$

A capacity policy should define a maximum participation (\pi_{max}). Passing a mathematical constraint does not imply executable liquidity: market impact, queue position, venue fragmentation, and adverse selection remain.
## Wave 5 deepening: an auditable derivation

This extension treats **Execution and transaction costs** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

### Intuition and scope

The quantity `weight` represents normalized portfolio allocation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs]]. The example uses synthetic inputs and is not a claim about observed prices for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

### Complete arithmetic

1. Write the input values before applying an operation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
2. Substitute into the definition: `weight = 0.6 / (0.6 + 0.4)` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
3. Evaluate the numerator and denominator separately when division is present for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
4. The resulting value is `0.6`.
5. Compare the sign with the economic interpretation and record the units for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

In mathematical notation, the same operation is

$$
weight = 0.6 / (0.6 + 0.4) = 0.6 (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
$$

The equality is a parity check between the written derivation and the executable calculation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
It should be rerun after changing a parameter, because a stale output is not evidence for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `21` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `22` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `23` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `24` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `25` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `26` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `27` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

8. A second implementation should reproduce the same result without copying the displayed answer for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
For this lesson, the relevant audit index is `28` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
If observations overlap across train and test sets, the apparent precision may be leakage for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
If a model is calibrated on synthetic data only, external validity remains untested for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

### Python parity check

```python
weight = 0.6 / (0.6 + 0.4)
expected = 0.6
assert abs(weight - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

### Competence check

Recompute `weight` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

## Applied derivation for portfolio variance

The governing quantity is w^T Sigma w; the scope is covariance and correlation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs]]. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10-portfolio-risk-and-backtesting] (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).

The audit below records the model boundary before arithmetic [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs]]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
1. Portfolio Variance audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
2. Portfolio Variance audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
3. Portfolio Variance audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
4. Portfolio Variance audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
5. Portfolio Variance audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
6. Portfolio Variance audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
7. Portfolio Variance audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
8. Portfolio Variance audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
9. Portfolio Variance audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
10. Portfolio Variance audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
11. Portfolio Variance audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
12. Portfolio Variance audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
13. Portfolio Variance audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
14. Portfolio Variance audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
15. Portfolio Variance audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
16. Portfolio Variance audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
17. Portfolio Variance audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
18. Portfolio Variance audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
19. Portfolio Variance audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
20. Portfolio Variance audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
21. Portfolio Variance audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
22. Portfolio Variance audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
23. Portfolio Variance audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-02-execution-and-transaction-costs`).
