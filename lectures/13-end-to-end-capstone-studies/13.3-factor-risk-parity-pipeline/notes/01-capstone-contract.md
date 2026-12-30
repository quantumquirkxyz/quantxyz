# 13.3 Capstone contract: leakage-safe factors and risk parity

## Intuition and definition

The pipeline must freeze a point-in-time universe, create features using only
past observations, estimate covariance on the training window, then solve the
portfolio problem. Equal risk contribution asks for $w_i(\Sigma w)_i$ to be
equal across assets.

## Complete numbers

With two uncorrelated assets and volatilities $10\%$ and $20\%$, inverse-vol
weights are proportional to $(10,5)$. Normalize: total $15$, so
$w_1=10/15=2/3$ and $w_2=5/15=1/3$. Each contribution is
$w_i^2\sigma_i^2$: $(2/3)^2(0.1)^2=0.00444444$ and
$(1/3)^2(0.2)^2=0.00444444$.

## Python parity check

```python
import numpy as np

w = np.array([2 / 3, 1 / 3])
sigma = np.array([0.10, 0.20])
assert np.allclose(w * w * sigma * sigma, [4 / 900, 4 / 900])
```

## Limitations

Estimated covariance is noisy and regime-dependent. A clean split, turnover,
capacity, multiple-testing controls, and post-publication replay are required.
