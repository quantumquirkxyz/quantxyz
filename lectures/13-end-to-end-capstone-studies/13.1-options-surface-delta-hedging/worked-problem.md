# Worked problem: options hedging error with costs

Three terminal hedging errors are $(-2,1,4)$ currency units.
Turnover is $(0.10,0.20,0.15)$ units and the cost rate is $0.50$ per unit.
The signed sum is $-2+1+4=3$, so mean error is $1$.
Absolute errors sum to $7$, so MAE is $7/3=2.3333333$.
Deviations from the mean are $(-3,0,3)$; their squared sum is $18$.
The unbiased variance is $18/(3-1)=9$, giving standard deviation $3$.
Turnover is $0.45$ and cost is $0.50(0.45)=0.225$.
Net signed error is $1-0.225=0.775$ under this cost convention.

The fixture manifest stores spot 100, strike 100, maturity 30/365, volatility 0.20,
rate 0.03, daily hedge interval, quote timestamp, and bid/ask spread.
Replay checks the errors and cost independently:

```python
import numpy as np

errors = np.array([-2.0, 1.0, 4.0])
turnover = np.array([0.10, 0.20, 0.15])
assert np.isclose(errors.mean(), 1.0)
assert np.isclose(np.abs(errors).mean(), 7.0 / 3.0)
assert np.isclose(0.50 * turnover.sum(), 0.225)
```

This verifies arithmetic, not profitability. The capstone must add an out-of-sample
path, bid/ask costs, no-arbitrage checks, and a model card with error sign,
rebalance schedule, tail quantiles, and failure cases.

The provenance record identifies the synthetic fixture by digest and records the
interpreter version. A changed seed or quote revision creates a new run rather
than overwriting the old result.

The error mean is a signed bias diagnostic; it can be zero while MAE remains large.
The standard deviation uses the sample denominator because these paths are a sample.
If paths are Monte Carlo draws, the manifest states the random generator and seed.
Changing the seed tests Monte Carlo uncertainty, not data provenance.
The capstone report shows an interval for mean error and a tail quantile.
Costs are charged at hedge timestamps, not at terminal time by convenience.
No conclusion follows from three synthetic paths alone.
The answer records the payoff and hedge conventions.
The answer records the cost units.
The answer records the replay seed.
The answer records the model-card limits.
The answer records the falsification baseline.
This makes the arithmetic independently auditable.
The error sign is explicit.
The fee rate is explicit.
The seed is explicit.
The limitation is explicit.

The payoff convention is long call and cash collateral.
The hedge delta is computed from the declared surface revision.
The quote filter rejects crossed or locked markets.
The calibration split precedes the hedging split.
The replay log records every rebalance timestamp.
The model card names the interpolation and extrapolation rules.
Changing either rule creates a new model version.
Tail loss is reported separately from average error.
This is a calculation audit, not a performance claim.
The falsification test is failure against the unhedged baseline after costs.
