# Execution and transaction costs

## Assumptions

Execution examples use deterministic fills and explicit fees. Slippage and
latency are included only when stated; results do not imply venue performance.

## 1. Order lifecycle

A research order passes through distinct timestamps:

\[
t_{\text{signal}}
\rightarrow t_{\text{decision}}
\rightarrow t_{\text{submit}}
\rightarrow t_{\text{ack}}
\rightarrow t_{\text{fill}}
\rightarrow t_{\text{settle}}.
\]

A backtest that collapses these times can use information or liquidity that did not exist at the decision point.

## 2. Signed cash flow

Let side (s\in\{+1,-1\}) denote buy (+1) and sell (-1). For fill quantity (q>0) at price (p>0), signed cash flow is

\[
\Delta C=-sqp.
\]

A buy consumes cash; a sell supplies cash. If an explicit fee (f\ge0) is charged in currency units,

\[
\Delta C_{\text{net}}=-sqp-f.
\]

The ledger must reconcile order quantity to fills:

\[
0\le\sum_{j\in\mathcal{F}(o)}q_j\le q_o.
\]

Overfills are invalid. Unfilled orders are not necessarily errors; they are an execution outcome that must be reported.

## 3. Spread and slippage

For quoted bid (b) and ask (a), with (a\ge b>0),

\[
\text{spread}=a-b,
\qquad
\text{relative spread}=\frac{a-b}{(a+b)/2}.
\]

A market buy crossing the ask has execution price (p=a+delta), where (delta\ge0) represents adverse slippage. The implementation must specify whether (delta) is absolute currency/asset or a fraction of price.

## 4. Turnover and cost-aware return

For portfolio weights (w_t), one-way turnover is

\[
\operatorname{TO}_t=\frac12\sum_i|w_{i,t}-w_{i,t-1}|.
\]

If the proportional cost rate is (c), cost is (c\operatorname{TO}_t) in return units. A simple net return is

\[
r^{net}_t=w_{t-1}^\top r_t-c\operatorname{TO}_t.
\]

All terms are dimensionless. Never subtract a currency amount from a return without normalizing by equity.

## 5. Capacity

If a trade of notional (N) uses average daily volume (ADV), participation is

\[
\pi=N/ADV.
\]

A capacity policy should define a maximum participation (\pi_{max}). Passing a mathematical constraint does not imply executable liquidity: market impact, queue position, venue fragmentation, and adverse selection remain.
