# 11.3 Constant-product automated market maker

## Intuition

An automated market maker (AMM) quotes a trade from pool reserves instead of a
central limit order book. In the simplest model, reserves $x$ and $y$ satisfy
$xy=k$ immediately before and after a fee-free swap.

## Derivation

Assume a fee-free swap, continuous reserves, and no oracle, gas, or smart-
contract failure during the calculation.

If a trader adds $\Delta x$, the new reserve is $x'=x+\Delta x$. Conservation
of the invariant gives

$$
x'y'=xy=k,
\qquad y'=\frac{xy}{x+\Delta x}.
$$

The amount received is $\Delta y=y-y'$. The marginal price before the trade is
$p=y/x$; the average execution price is $\Delta y/\Delta x$ and is lower due
to curvature.

## Worked numbers

Let $x=y=1{,}000$ and $\Delta x=100$. Then $k=1{,}000{,}000$ and

$$
y'=\frac{1{,}000{,}000}{1{,}100}=909.090909,
\qquad
\Delta y=1{,}000-909.090909=90.909091.
$$

The average output per input is $90.909091/100=0.909091$, below the initial
price of $1$. This is price impact, not a guaranteed loss or profit.

## Pitfalls and bridge

Real pools include fees, discrete ticks, oracle risk, gas, MEV, and smart-
contract risk. The notebook plots the invariant curve and checks the invariant
after several synthetic swaps.
