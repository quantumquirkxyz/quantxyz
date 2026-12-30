# Worked problem: price a deterministic payoff

## Intuition and assumptions

Discounting translates a future unit of currency into its present equivalent.
Assume a deterministic payoff, a continuously compounded annual rate, no
default, no interim cash flow, no fees, and a two-year horizon.

## Complete calculation

Given $X_T=125$, $T=2$, and $r=0.04$, first multiply the rate by time:

$$
rT=0.04\times2=0.08.
$$

The discount factor is therefore

$$
D(0,T)=e^{-rT}=e^{-0.08}=0.9231163464.
$$

Multiplying the future payoff by that factor gives

$$
V_0=D(0,T)X_T=0.9231163464\times125=115.3895433.
$$

The units are currency units today. The result is not the expected value of a
risky payoff; it is the value under the stated deterministic assumptions.

## Python parity check

```python
from math import exp

discount_factor = exp(-0.04 * 2.0)
present_value = discount_factor * 125.0
assert abs(discount_factor - 0.9231163464) < 1e-10
assert abs(present_value - 115.3895433) < 1e-7
```
