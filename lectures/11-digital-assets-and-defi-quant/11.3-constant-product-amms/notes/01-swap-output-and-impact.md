# 11.3 Constant-product AMMs: output and price impact

## Intuition and definition

An AMM with reserves $x,y$ preserves $xy=k$ after the fee-adjusted trade.
For effective input $\Delta x'=(1-\phi)\Delta x$,

$$\Delta y=\frac{y\Delta x'}{x+\Delta x'}.$$

## Complete numbers

Let $x=y=1{,}000$, input $\Delta x=100$, and fee $\phi=0.003$. The fee is
$0.3$, effective input is $99.7$, and output is

$$\Delta y=\frac{1000(99.7)}{1000+99.7}=90.661089.$$

The reserve-in after the trade is $1{,}100$ and reserve-out is
$909.338911$. Their product is approximately $1{,}000{,}272.8$, larger than
the pre-trade invariant because the fee stays in the pool.

## Python parity check

```python
from quantxyz.crypto.amm import constant_product_swap

result = constant_product_swap(1000.0, 1000.0, 100.0, 0.003)
assert abs(result.amount_out - 90.661089) < 1e-6
assert result.fee_paid == 0.3
```

## Limitations

This is a two-token, no-hook, no-concentrated-liquidity abstraction. Gas,
oracle risk, MEV, and reordering are not represented by the invariant.
