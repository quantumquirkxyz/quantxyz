# Solved problem: book metrics

## Assumptions

The displayed book is deterministic and all quantities use quote currency per
asset and asset units.

Given $(b,a,q_b,q_a)=(99,101,4,6)$:

$$m=\frac{99+101}{2}=100,\quad s=101-99=2,
\quad s/m=2/100=0.02,$$

$$I=\frac{4-6}{4+6}=-0.2.$$

A buy order fills $2$ units at $101$ and $3$ units at $102$. The total cost
is $202+306=508$, quantity is $2+3=5$, and
$\operatorname{VWAP}=508/5=101.6$. The cost above midpoint is $1.6$ per unit.
