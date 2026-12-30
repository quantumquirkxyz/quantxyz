# 7.2 Duration, convexity, and DV01

## Intuition and definition

Duration is the first derivative of price with respect to yield; convexity is
the second derivative. For continuously compounded yield $y$,

$$D_M=-\frac{1}{P}\frac{dP}{dy},\qquad K=\frac{1}{P}\frac{d^2P}{dy^2}.$$

The money sensitivity for a one-basis-point move is
$DV01=-dP/dy\times0.0001$.

## Complete derivation and numbers

For a two-year cash-flow vector $(5,105)$ at $y=0.04$, the price is
$P=5e^{-0.04}+105e^{-0.08}=101.731164$. The duration numerator is
$5e^{-0.04}+2(105e^{-0.08})=198.658381$, hence
$D_M=198.658381/101.731164=1.952778$.

The convexity numerator is $5e^{-0.04}+4(105e^{-0.08})=392.512815$, so
$K=392.512815/101.731164=3.858989$. For $\Delta y=0.001$,

$$\Delta P\approx-101.731164(1.952778)(0.001)+\tfrac12(101.731164)(3.858989)(0.001)^2=-0.196324.$$

## Python parity check

```python
from quantxyz.instruments.bonds import macaulay_duration, convexity, present_value

cashflows = [5.0, 105.0]
price = present_value(cashflows, 0.04)
assert abs(price - 101.731164) < 1e-5
assert abs(macaulay_duration(cashflows, 0.04) - 1.952778) < 1e-5
assert convexity(cashflows, 0.04) > 0
```

## Limitations

One duration is a parallel-shift approximation. Callable bonds and curves with
non-parallel movements require key-rate or scenario sensitivities.
