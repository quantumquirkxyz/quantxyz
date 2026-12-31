# Worked problem: Black–Scholes parity with a dividend yield

## Sensitivity and implementation checks

The parity identity is a replication statement, so it is independent of the
volatility used to value the two options:

$$

C_0-P_0=S_0-Ke^{-rT}=100-100e^{-0.05}=4.87705755.

$$

Using the computed call and put gives (10.45058357-5.57352602=4.87705755),
so the residual is below the displayed rounding precision.  The identity would
fail if the call and put used different strikes, maturities, or discount curves.

For a dividend yield (q), the right side becomes (S_0e^{-qT}-Ke^{-rT}).
This is a model extension, not a correction to the zero-dividend calculation.
The call delta is (N(d_1)), while the put delta is (N(d_1)-1); their
difference is one, matching the derivative of parity with respect to spot.

The lower bound for the call is (max(S_0-Ke^{-rT},0)), and the computed call
lies above it because optionality has positive time value.  A numerical
implementation should test positivity, monotonicity in spot, and the parity
residual at several volatilities rather than checking one printed number.

For this synthetic example, changing volatility changes both option values but
should leave (C_0-P_0) unchanged.  Changing the interest rate changes the
discounted strike and therefore changes the parity difference.  These limiting
tests separate a pricing-function defect from a transcription or convention
error.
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
