# 11.4 Impermanent loss and LVR

## Definition

For a 50/50 constant-product pool and price ratio $p$, pool value relative to
holding both assets is $2\sqrt{p}/(1+p)$. Impermanent loss is therefore

$$IL(p)=\frac{2\sqrt{p}}{1+p}-1.$$

## Complete numbers

If price doubles, $p=2$, $\sqrt{2}=1.41421356$, and

$$IL(2)=\frac{2(1.41421356)}{3}-1=-0.05719096.$$

The pool is $5.719096\%$ below passive holding before fees. This is an
opportunity-cost comparison, not necessarily a realized cash loss.

## Python parity check

```python
from quantxyz.crypto.lvr import impermanent_loss

assert abs(impermanent_loss(2.0) + 0.0571909584) < 1e-9
assert impermanent_loss(1.0) == 0.0
```

## Limitations

Concentrated liquidity makes the inventory path range-dependent. LVR also
depends on the rebalancing benchmark and the price path, not only its endpoint.
