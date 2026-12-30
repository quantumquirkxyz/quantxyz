# Worked problem — BSM parity and implied volatility

## Independent checks on the implied-volatility calculation

The parity calculation first fixes the put value from the call:

$$
P_0=C_0-S_0+Ke^{-rT}=5.5735260223.
$$

This relation does not identify volatility by itself.  Implied volatility is
the root of (f(\sigma)=C_{BS}(\sigma)-C_{\mathrm{mkt}}), with (\sigma>0).
For a non-expired vanilla call, vega is positive, so the price is strictly
increasing in volatility under the standard Black--Scholes assumptions.  The
root is therefore unique when the market price lies strictly between the
no-arbitrage bounds.

At each Newton iteration, retain the price, residual, vega, and updated
volatility.  Reject an update that is non-positive or leaves a declared bracket;
fall back to bisection in that case.  Stopping on a small volatility increment
alone is unsafe when vega is small, because the price residual may remain large.

The numerical audit should check both
(\left|C_{BS}(\widehat\sigma)-C_{\mathrm{mkt}}\right|) and the bracket width.
It should also recompute the price using the same discounting convention as the
parity calculation.  A mismatch between continuously compounded and periodic
rates can look like an implied-volatility effect while actually being a unit
error.

A useful perturbation test raises the market call price while holding the other
inputs fixed; monotonicity predicts a higher implied volatility.  Raising the
strike while holding the price fixed has no universal direction without checking
the full moneyness and discounting configuration, so that conclusion must be
computed rather than guessed.
## Intuition and assumptions

Put–call parity is a replication identity. A call plus a discounted strike
cash flow has the same terminal value as a put plus the stock. Implied
volatility reverses the pricing map. Use European options with
$S_0=100$, $K=100$, $T=1$, $r=0.05$, $q=0$, and $\sigma=0.20$.

## Step 1 — price the call and put

$$d_1=\frac{\ln(100/100)+(0.05+0.5(0.20)^2)(1)}{0.20\sqrt{1}}=0.35,$$

$$d_2=d_1-0.20\sqrt{1}=0.15.$$

With $N(d_1)=0.6368306512$, $N(d_2)=0.5596176924$, and
$e^{-0.05}=0.9512294245$:

$$C_0=100(0.6368306512)-100(0.9512294245)(0.5596176924)=10.4505835722,$$

$$P_0=100(0.9512294245)(1-0.5596176924)-100(1-0.6368306512)
=5.5735260223.$$

## Step 2 — verify parity

$$C_0-P_0=10.4505835722-5.5735260223=4.8770575499,$$

$$S_0-Ke^{-rT}=100-100(0.9512294245)=4.8770575499.$$

The full-precision implementation checks that the absolute residual is below
$10^{-10}$; displayed decimals are rounded for readability.

## Step 3 — invert the synthetic call

Define

$$f(\sigma)=C_{BS}(\sigma)-10.4505835722.$$

Newton–Raphson follows from the first-order expansion

$$0\approx f(\sigma_n)+f'(\sigma_n)(\sigma_{n+1}-\sigma_n),$$

so, because $f'(\sigma)=\mathrm{Vega}(\sigma)$,

$$\sigma_{n+1}=\sigma_n-\frac{f(\sigma_n)}{\mathrm{Vega}(\sigma_n)}.$$

Starting at $\sigma_0=0.30$ gives approximately
$0.3000000000\to0.2003599613\to0.2000000169\to0.2000000000$. The production
routine keeps a positive bracket and falls back to its midpoint when Newton
leaves the bracket.

## Failure modes and code bridge

Invalid prices are rejected instead of silently fitted. Small vega can make a
Newton step unstable, and rounded prices can make the last displayed digit
unrecoverable. See `src/quantxyz/pricing/volatility.py` and the executable
notebook for the corresponding residual and parity assertions.
