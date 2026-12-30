# 13.1 Capstone contract: options surface and discrete hedging

## Intuition

The capstone is a chain: specify quotes, calibrate a surface, test arbitrage,
hedge at discrete times, and report hedging error after costs. A chart without
the contract, split, and replay seed is not a research result.

## Definition and numerical target

For a delta-hedged option with portfolio values $V_t$, the hedging error is
$E_T=V_T-\text{payoff}_T$. If simulated terminal errors are $(-1,2,3)$,
the sample mean is $(-1+2+3)/3=4/3=1.333333$ and the mean absolute error is
$(1+2+3)/3=2$.

## Python parity check

```python
import numpy as np

errors = np.array([-1.0, 2.0, 3.0])
assert np.isclose(errors.mean(), 4.0 / 3.0)
assert np.isclose(np.abs(errors).mean(), 2.0)
```

## Limitations

Synthetic option quotes cannot establish live calibration quality. The study
must include bid/ask costs, no-arbitrage diagnostics, and an out-of-sample path.
