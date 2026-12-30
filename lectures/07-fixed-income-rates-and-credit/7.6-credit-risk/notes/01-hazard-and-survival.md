# 7.6 Hazard rates, survival, and a structural default threshold

## Intuition and definition

With a constant hazard rate $h$, survival to time $t$ is

$$S(t)=\Pr(\tau>t)=e^{-ht}.$$

The default probability over $[0,t]$ is $1-S(t)$. A reduced-form model does
not explain why the issuer defaults; it models the arrival intensity.

## Complete numbers

For $h=0.02$ and $t=3$, $ht=0.06$ and $e^{-0.06}=0.94176453$. Thus
$S(3)=94.176453\%$ and the cumulative default probability is
$1-0.94176453=0.05823547$, or $5.823547\%$.

If recovery is $40\%$, a rough expected loss per unit notional is
$0.05823547(1-0.40)=0.03494128$ before discounting and timing effects.

## Python parity check

```python
from math import exp

survival = exp(-0.02 * 3.0)
assert abs(survival - 0.9417645336) < 1e-9
assert abs((1 - survival) * 0.60 - 0.0349412798) < 1e-9
```

## Limitations

Hazard rates, recovery, and discounting are uncertain and may be correlated.
The arithmetic is educational, not a credit opinion.
