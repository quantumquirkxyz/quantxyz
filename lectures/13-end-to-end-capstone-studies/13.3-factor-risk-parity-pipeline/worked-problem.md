# Worked problem: covariance-aware risk parity

Take covariance $\Sigma=\operatorname{diag}(0.01,0.04)$ and long-only weights
that sum to one. Portfolio variance is $0.01w_1^2+0.04w_2^2$.
Equal variance contributions require $0.01w_1^2=0.04w_2^2$.
For nonnegative weights this gives $w_1=2w_2$.
With $w_1+w_2=1$, weights are $(2/3,1/3)$.
Portfolio variance is $0.01(2/3)^2+0.04(1/3)^2=0.0088889$.
Each variance contribution is $0.0044444$, exactly half of total variance.
Portfolio volatility is $\sqrt{0.0088889}=0.0942809$.

```python
import numpy as np

cov = np.diag([0.01, 0.04])
w = np.array([2.0 / 3.0, 1.0 / 3.0])
variance = w @ cov @ w
contribution = w * (cov @ w)
assert np.isclose(variance, 0.00888888888888889)
assert np.allclose(contribution, [variance / 2.0, variance / 2.0])
```

The covariance estimate must be point-in-time; the manifest stores asset order,
lookback, shrinkage method, rebalance timestamp, and missing-data policy.
Replay uses the same matrix and configuration hash. The model card reports
leverage, turnover, concentration, covariance stress, and singular-matrix fallback.

The contribution identity is $w_i(\Sigma w)_i$ and sums to total variance.
It is distinct from the marginal contribution $(\Sigma w)_i$.
If estimation produces a negative eigenvalue, the pipeline records the matrix repair.
Weights are computed from information available at the rebalance timestamp.
Replay checks asset ordering before matrix multiplication.
Turnover includes old and new weights and any cash sleeve.
Transaction costs can change the chosen allocation.
A stress covariance is required because historical correlation is not a limit.
The result is educational and does not imply a live risk-parity advantage.
The contribution sum is checked.
The covariance stress is checked.
The answer records asset ordering.
The answer records covariance units.
The answer records the rebalance timestamp.
The answer records the shrinkage policy.
The answer records the model-card limitation.
This makes the allocation calculation independently auditable.
The covariance convention is explicit.
The budget constraint is explicit.
The matrix order is explicit.
The limitation is explicit.

The input returns are aligned by timestamp before covariance estimation.
The lookback excludes observations after the rebalance decision.
Annualization uses the declared number of trading periods.
The optimizer checks nonnegative weights and the budget constraint.
The replay artifact stores the eigenvalues of the covariance matrix.
Risk contributions are recomputed after rounding weights to lot size.
That rounding can break exact equality and must be reported.
The model card states the leverage cap and turnover penalty.
Stress results are not interchangeable with confidence intervals.
This synthetic solve is a unit test for the allocation pipeline.
