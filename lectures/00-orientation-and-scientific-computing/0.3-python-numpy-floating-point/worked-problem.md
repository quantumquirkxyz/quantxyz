# Worked problem: compounded vector returns

## Intuition and assumptions

Each period multiplies wealth by $1+R_t$. Therefore wealth is compounded by a
product, not by the arithmetic sum of returns. Assume the three returns are
sequential, fully reinvested, and measured after all costs.

## Complete calculation

Start with one currency unit and apply the first return:

$$
W_1=1(1+0.02)=1.02.
$$

Apply the second return:

$$
W_2=1.02(1-0.01)=1.02(0.99)=1.0098.
$$

Apply the third return:

$$
W_3=1.0098(1+0.03)=1.0098(1.03)=1.039194.
$$

Thus the exact compounded wealth change is

$$
W_3-1=0.039194=3.9194\%.
$$

The arithmetic sum is $0.02-0.01+0.03=0.04=4\%$, which is only a rough
first-order approximation and is not the realized compounded change.

## Python parity check

```python
import numpy as np

returns = np.array([0.02, -0.01, 0.03])
wealth = np.prod(1.0 + returns)
assert np.isclose(wealth, 1.039194, atol=1e-12)
assert np.isclose(wealth - 1.0, 0.039194, atol=1e-12)
```
