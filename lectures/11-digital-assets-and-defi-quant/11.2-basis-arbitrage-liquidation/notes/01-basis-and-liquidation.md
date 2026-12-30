# 11.2 Basis, cash-and-carry, and liquidation arithmetic

## Definition

Simple annualized basis for spot $S$, futures price $F$, and days $d$ is

$$b=\left(\frac{F}{S}-1\right)\frac{365}{d}.$$

For isolated leverage $L$ and maintenance margin $m$, a simplified long
liquidation estimate is $P_{liq}=P_0[1-(1/L-m)]$.

## Complete numbers

With $S=100$, $F=101$, $d=30$,
$b=(101/100-1)(365/30)=0.1216667$, or $12.16667\%$ annualized.

With $P_0=100$, $L=5$, $m=0.05$, the allowable adverse move is
$1/5-0.05=0.15$, so $P_{liq}=100(1-0.15)=85$.

## Python parity check

```python
from quantxyz.crypto.perpetuals import annualized_basis
from quantxyz.crypto.liquidation import liquidation_price

assert abs(annualized_basis(100.0, 101.0, 30.0) - 0.1216666667) < 1e-9
assert liquidation_price(100.0, 5.0, 0.05) == 85.0
```

## Limitations

Real liquidation engines include fees, maintenance tiers, mark prices, partial
liquidation, insurance funds, and cross-margin offsets.
