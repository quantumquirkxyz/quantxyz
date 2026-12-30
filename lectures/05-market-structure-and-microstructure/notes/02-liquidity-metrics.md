# Liquidity metrics: spread, depth, and impact

## Assumptions

The book is a deterministic snapshot, quantities are positive, and prices are
quote currency per asset. These metrics describe the snapshot and do not imply
that displayed liquidity will remain available.

For best bid $b=99$ and ask $a=101$, midpoint $m=(a+b)/2=100$ and quoted
spread $s=a-b=2$. The relative spread is $s/m=0.02$. If bid and ask sizes are
$q_b=4$ and $q_a=6$, imbalance is

$$I=\frac{q_b-q_a}{q_b+q_a}=\frac{4-6}{10}=-0.2.$$

For a market buy consuming $(2,3)$ units at prices $(101,102)$, notional is
$2(101)+3(102)=508$ and quantity is $5$. Thus VWAP is
$508/5=101.6$, with implementation shortfall relative to midpoint
$101.6-100=1.6$ quote currency per asset.

## References

O'Hara, M. (1995). *Market Microstructure Theory*. Blackwell.
