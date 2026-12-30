# Worked problem: convert a simple return

## Intuition and assumptions

The price ratio is the growth factor. A simple return reports the excess of
that factor over one; a continuously compounded annual rate is the logarithm
of the same factor divided by the number of years. Assume no deposits,
withdrawals, dividends, fees, or negative prices.

## Complete calculation

Starting at $V_0=500$ and ending at $V_T=535$ after $T=2$ years, compute the
growth factor first:

$$
G=\frac{V_T}{V_0}=\frac{535}{500}=1.07.
$$

The simple total return is

$$
R=G-1=1.07-1=0.07=7\%.
$$

The total log return is

$$
r_{total}=\ln(G)=\ln(1.07)=0.0676586485.
$$

The continuously compounded annual rate is

$$
r_{annual}=\frac{r_{total}}{T}=\frac{0.0676586485}{2}
=0.0338293243=3.38293243\%.
$$

Finally, reconstruct the ending value:

$$
V_0e^{Tr_{annual}}=500e^{2(0.0338293243)}\approx535.
$$

The arithmetic sum $7\%+7\%$ would describe neither the two-year simple
return nor the annual continuous rate.

## Python parity check

```python
import math

growth = 535.0 / 500.0
simple = growth - 1.0
annual_log = math.log(growth) / 2.0
reconstructed = 500.0 * math.exp(2.0 * annual_log)
assert math.isclose(simple, 0.07, abs_tol=1e-12)
assert math.isclose(reconstructed, 535.0, abs_tol=1e-10)
```
