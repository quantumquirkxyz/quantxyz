# 7.4 Nelson–Siegel factors and a par swap rate

## Definition

The Nelson–Siegel zero-yield curve is

$$y(\tau)=\beta_0+\beta_1\frac{1-e^{-\tau/\lambda}}{\tau/\lambda}+\beta_2\left(\frac{1-e^{-\tau/\lambda}}{\tau/\lambda}-e^{-\tau/\lambda}\right).$$

$\beta_0$ controls long-run level, $\beta_1$ slope, $\beta_2$ curvature,
and $\lambda$ the location of the curvature hump.

## Complete numbers

Set $\beta_0=0.04$, $\beta_1=-0.01$, $\beta_2=0.02$, $\lambda=2$, and
$\tau=2$. Then $e^{-1}=0.36787944$ and
$A=(1-e^{-1})/1=0.63212056$. The curvature factor is
$A-e^{-1}=0.26424112$. Therefore

$$y(2)=0.04-0.01(0.63212056)+0.02(0.26424112)=0.0389636168.$$

More exactly, $0.04-0.0063212056+0.0052848224=0.0389636168$.

For a two-payment par swap with discount factors $D_1,D_2$, the fixed rate is
$K=(1-D_2)/(D_1+D_2)$; this follows by setting fixed-leg PV equal to the
floating-leg PV.

## Python parity check

```python
from math import exp

tau, lam = 2.0, 2.0
a = (1 - exp(-tau / lam)) / (tau / lam)
y = 0.04 - 0.01 * a + 0.02 * (a - exp(-tau / lam))
assert abs(y - 0.0389636168) < 1e-10
```

## Limitations

Parametric smoothness is a modelling choice; it can hide local market quotes.
Calibration residuals and instrument conventions must be reported.
