# 0.4 Reproducible data frame and figure

## Intuition

A research figure is an output of a declared transformation, not an image
manually copied from a chart. The input schema, sort order, missing-value rule,
seed, and plotting code must be recoverable.

## Definition and calculation

For observations $x_1,\ldots,x_n$, the arithmetic mean is

$$\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i.$$

For $x=(2,4,6)$, the numerator is $2+4+6=12$, the count is $n=3$, and
$\bar{x}=12/3=4$.

## Python parity check

```python
import pandas as pd

frame = pd.DataFrame({"return": [0.01, -0.02, 0.03]})
assert frame["return"].mean() == (0.01 - 0.02 + 0.03) / 3
```

## Limitations

An attractive plot cannot establish causality. Always report the sampling
window, transformation, and uncertainty alongside the visualization.
