# Worked problem: Black–Scholes parity with a dividend yield

## Problem

Use $S_0=100$, $K=100$, $T=1$, $r=0.05$, $q=0.02$, and $\sigma=0.20$.
Assume the call value is $C_0=9.227005$. Compute the put value from
put--call parity and check the arithmetic.

## Solution

For a continuously compounded dividend yield,

$$
C_0-P_0=S_0e^{-qT}-Ke^{-rT}.
$$

Compute the two discounted quantities separately:

$$
S_0e^{-qT}=100e^{-0.02}=98.01986733,
$$

$$
Ke^{-rT}=100e^{-0.05}=95.12294245.
$$

Therefore

$$
C_0-P_0=98.01986733-95.12294245=2.89692488.
$$

Rearrange to isolate the put:

$$
P_0=C_0-(C_0-P_0)=9.227005-2.89692488=6.33008012.
$$

The result is consistent with the lower bound

$$
P_0\ge\max(Ke^{-rT}-S_0e^{-qT},0)=0,
$$

and the upper bound $P_0\le Ke^{-rT}=95.12294245$.

## Sanity check

The sign matters: increasing $q$ reduces the present value of stock ownership,
so the parity term $S_0e^{-qT}-Ke^{-rT}$ decreases and the put value increases
when the call is held fixed. This is a parity identity, not a statement about
profit after transaction costs.
