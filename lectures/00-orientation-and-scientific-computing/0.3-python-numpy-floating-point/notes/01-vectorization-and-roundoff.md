# 0.3 Vectorization and floating-point accuracy

## Intuition and definition

Vectorization applies one mathematical operation to an array rather than
writing a separate loop for every observation. Floating-point numbers are
finite binary approximations, so subtraction of nearly equal numbers can lose
significant digits.

For returns $R_t=P_t/P_{t-1}-1$, a vectorized array computes every $R_t$ from
the same formula. The log-return identity is $r_t=\log(P_t)-\log(P_{t-1})$.

## Derivation and complete numbers

Take prices $(100, 101, 100.50)$. First return:

$$R_1=101/100-1=0.01.$$

Second return:

$$R_2=100.50/101-1=-0.00495049505.$$

The wealth check is $100(1+R_1)(1+R_2)=100.50$, while the sum of simple
returns is $0.00504950495$ and is not the compounded result.

## Python parity check

```python
import numpy as np

prices = np.array([100.0, 101.0, 100.5])
returns = prices[1:] / prices[:-1] - 1.0
assert np.allclose(100.0 * np.prod(1.0 + returns), 100.5)
assert np.allclose(returns, [0.01, -0.00495049505])
```

## Limitations

Vectorization improves clarity and speed but does not repair bad timestamps,
missing prices, or look-ahead leakage.
