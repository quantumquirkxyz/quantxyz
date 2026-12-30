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

Suppose the same table contains three daily returns $0.01$, $-0.02$, and
$0.03$. The mean return is

$$
\bar{r}=\frac{0.01+(-0.02)+0.03}{3}=\frac{0.02}{3}=0.0066666667.
$$

If the rows arrive out of order, a cumulative-wealth chart can be wrong even
when the individual values are correct. Sort by the declared timestamp before
computing the cumulative product:

$$
W_t=W_0\prod_{i=1}^{t}(1+r_i).
$$

For $W_0=100$, the three ordered observations produce

$$
W_3=100(1.01)(0.98)(1.03)=101.9606.
$$

The figure must therefore state the order, the initial wealth, and whether
returns include fees or distributions.

## Python parity check

```python
import pandas as pd

frame = pd.DataFrame({"return": [0.01, -0.02, 0.03]})
assert frame["return"].mean() == (0.01 - 0.02 + 0.03) / 3
```

## Limitations

An attractive plot cannot establish causality. Always report the sampling
window, transformation, missing-value policy, units, and uncertainty alongside
the visualization. A deterministic seed makes random sampling repeatable, but
it does not make a biased sample representative.
