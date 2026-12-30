# 7.3 Bootstrapping par, spot, and forward curves

## Intuition and definition

A par rate is the coupon that prices a bond at par. A spot rate discounts one
cash flow at one maturity. Bootstrapping solves the first unknown discount
factor, then uses it to solve the next.

For annual coupon $c$ and par price $1$ at maturity $n$,

$$1=\sum_{j=1}^{n-1}\frac{c}{(1+z_j)^j}+\frac{1+c}{(1+z_n)^n}.$$

## Complete numbers

Let $c=0.05$ and par rates be $(0.05,0.055)$. At one year,
$1=(1.05)/(1+z_1)$, hence $z_1=0.05$. At two years,

$$1=\frac{0.05}{1.05}+\frac{1.05}{(1+z_2)^2}.$$

The first term is $0.04761905$; the remaining discount factor is
$0.95238095/1.05=0.90607710$; therefore
$z_2=0.05000000$ for this internally consistent example.

The one-to-two-year forward rate is
$((1+z_1)^1/(1+z_2)^2)^{1}-1=1.05/1.1025-1=-0.04761905$ only if the formula is
misapplied. The correct discount-factor ratio is
$D(1)/D(2)=1.05^{-1}/1.05^{-2}=1.05$, so the forward is $5\%$.

## Python parity check

```python
from quantxyz.curves.bootstrapping import bootstrap_spot_rates

spots = bootstrap_spot_rates([0.05, 0.05])
assert abs(spots[0] - 0.05) < 1e-12
assert abs(spots[1] - 0.05) < 1e-12
```

## Limitations

Real curves require day-count conventions, settlement dates, interpolation,
coupon frequencies, and instrument-quality controls.
