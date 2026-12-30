# Worked problem: a fee-adjusted constant-product swap

We study a synthetic pool with $x=500$ units of token X and $y=2{,}000$
units of token Y. A trader sells $50$ X, and the pool charges a fee
$f=0.003$. The objective is to compute the output, compare it with a
zero-fee swap, measure execution price and price impact, and verify the
constant-product invariant.

## 1. Model and units

The pool follows the constant-product rule

$$
xy=k.
$$

Before the trade,

$$
k=500\times2{,}000=1{,}000{,}000.
$$

The fee is taken from the trader's input. Therefore the amount that moves the
pricing curve is

$$
\Delta x_{\text{effective}}=50(1-0.003)=49.85.
$$

The trader transfers $50$ X, but only $49.85$ X determines the quoted output.
The remaining $0.15$ X stays in the pool as fee revenue under this simplified
accounting convention.

## 2. Zero-fee comparison

With no fee, the post-trade X reserve would be $550$. Solving the invariant for
the new Y reserve gives

$$
y'_0=\frac{1{,}000{,}000}{550}=1{,}818.181818.
$$

The trader receives

$$
\Delta y_0=2{,}000-1{,}818.181818=181.818182.
$$

The effective execution price is $50/181.818182=0.275$ X per Y. The
pre-trade marginal spot price is $x/y=0.25$ X per Y, so even the zero-fee
execution is more expensive than the infinitesimal price because the trade
moves along the curve.

## 3. Swap with a 0.30% fee

The curve sees $49.85$ X, so the output is

$$
\Delta y_f=\frac{2{,}000\times49.85}{500+49.85}=181.322178776.
$$

The trader's effective execution price, including the full $50$ X paid, is

$$
p_{\text{exec}}=\frac{50}{181.322178776}=0.275752\;\text{X/Y}.
$$

The fee reduces output by $0.496003$ Y, or $0.2728\%$ relative to the
zero-fee output for this trade size.

## 4. Marginal price and price impact

The pool's initial marginal price is $p_0=x/y=0.25$ X per Y. The average
execution price in the zero-fee case is $0.275$, so the curve-induced impact is

$$
\frac{0.275-0.25}{0.25}=10\%.
$$

With the fee included in the trader's payment, the total execution price is
$0.275752$ and the combined fee-plus-impact premium is

$$
\frac{0.275752-0.25}{0.25}=10.3008\%.
$$

These are average prices. The marginal post-trade price is different. After
the fee-adjusted swap the reserves are approximately

$$
x'=550,\qquad y'=1{,}818.677821.
$$

Thus the post-trade marginal price is $x'/y'=0.302418$ X per Y under the
reserve convention used here. A protocol implementation must document whether
the fee is included in the invariant reserve or tracked separately.

## 5. Slippage curve

The same calculation for several input sizes gives the following synthetic
slippage table. The quoted price uses the initial spot price $0.25$ X/Y.

| Input X | Effective input X | Output Y | Average price X/Y | Premium over spot |
|---:|---:|---:|---:|---:|
| 1 | 0.997 | 3.974 | 0.2516 | 0.64% |
| 10 | 9.970 | 39.099 | 0.2558 | 2.32% |
| 25 | 24.925 | 95.156 | 0.2627 | 5.08% |
| 50 | 49.850 | 181.322 | 0.2758 | 10.30% |
| 100 | 99.700 | 332.666 | 0.3003 | 20.12% |

The curve is nonlinear: doubling the input does not merely double the price
impact. This is why a backtest that assumes a fixed spread can overstate AMM
capacity.

## 6. Invariant and fee verification

The effective pricing reserves satisfy

$$
(x+49.85)(y-181.322178776)\approx1{,}000{,}000.
$$

Using the full reserve that contains the fee gives a value greater than the
initial $k$; the difference is fee revenue. In production, test the exact
protocol reserve accounting rather than assuming every AMM uses this convention.

## 7. Python verification

```python
from math import isclose
import pytest

x, y, dx, fee = 500.0, 2_000.0, 50.0, 0.003
k = x * y
effective = dx * (1.0 - fee)
dy = y * effective / (x + effective)
dy_zero_fee = y * dx / (x + dx)

assert isclose(dy, 181.322178776, rel_tol=1e-10)
assert dy < dy_zero_fee
assert (x + effective) * (y - dy) == pytest.approx(k)
assert (x + dx) * (y - dy) > k
```

The executable repository implementation in `src/quantxyz/crypto/` should be
used for a production test; the displayed arithmetic makes the assumptions
auditable by hand. The calculation does not model latency, oracle risk, gas,
MEV, concentrated liquidity, or adverse selection.

## Competence check

Recompute the output for a $25$ X trade, then explain why its percentage impact
is not half of the impact of a $50$ trade. State which reserve accounting
convention your implementation uses and write the invariant test that would fail
if the convention changed.
