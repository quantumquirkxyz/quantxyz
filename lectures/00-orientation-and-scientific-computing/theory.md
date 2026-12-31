# Domain theory: orientation and scientific computing

Domain 00 is the entry contract for the rest of the curriculum. It connects
the economic question to a measurable quantity, then connects the quantity to
an auditable numerical experiment. The four canonical sub-tracks are ordered:

1. **0.1 — How quantitative finance works:** distinguish pricing under
   $\mathbb{Q}$, forecasting under $\mathbb{P}$, and risk measurement.
2. **0.2 — Algebra, logs, and compounding:** derive discounting, simple
   returns, log returns, and multiplicative wealth.
3. **0.3 — Python, NumPy, and accuracy:** implement those identities without
   confusing floating-point residuals with economic effects.
4. **0.4 — Data, plots, and reproducibility:** make transformations and figures
   recoverable from declared inputs and code.

## Conceptual bridge

The first discipline is to separate three objects that are often conflated:

- a financial quantity, such as a simple return or discounted cash flow;
- an estimator, which maps observed data to a numerical answer; and
- a decision rule, which acts on that answer under costs and constraints.

For a price process observed at dates $t_{k-1}<t_k$, the simple return is

$$
R_k=\frac{P_{t_k}-P_{t_{k-1}}}{P_{t_{k-1}}},
$$

where $P_{t_{k-1}}>0$. The log return is defined only under the same positivity
condition:

$$
r_k=\log P_{t_k}-\log P_{t_{k-1}}=\log(1+R_k).
$$

The identity $1+R_k=P_{t_k}/P_{t_{k-1}}$ is exact; treating a sample average of
$r_k$ as a forecast is a modelling choice and requires a separate validation
design. Likewise, a discount factor $D(0,T)=e^{-yT}$ assumes a continuously
compounded yield $y$ and a year fraction $T$ in consistent units.

## Computational contract

Every Domain 00 experiment must state its input schema, units, timezone,
sampling frequency, seed, numerical tolerance, and output path. A plot is a
diagnostic of the declared synthetic calculation, not evidence of a live edge.
Floating-point arithmetic is finite: equality checks should use a tolerance
when rounding is expected, while invariant violations should fail loudly.

The assumptions are explicit: examples are synthetic, prices and values used
inside logarithms are positive, and no result is evidence of a live trading
edge. Read the note inside each sub-track and run the practical notebook in
`0.2-algebra-exponentials-logs-compounding/notebooks/` before moving to Domain
01.
