# 6.8 Volatility surfaces, SVI, and static diagnostics

## Intuition and prerequisites

An implied-volatility surface stores a volatility quote for each strike and
maturity. A smile is strike dependence; a term structure is maturity
dependence. SVI models one maturity slice through total variance.

```mermaid
flowchart TD
    Quotes[Price quotes] --> IV[Implied vols]
    IV --> Slice[Total variance slices]
    Slice --> SVI[SVI fit]
    SVI --> Checks[Calendar and convexity diagnostics]
```

## Definitions and assumptions

With log-moneyness $k=\ln(K/F)$, raw SVI is

$$w(k)=a+b[\rho(k-m)+\sqrt{(k-m)^2+\sigma^2}].$$

Here $w$ is total variance. A useful fit must also be tested for non-negative
variance, calendar monotonicity, and call-price convexity on the finite grid.

## Derivation

For observations $(k_i,w_i)$, least squares minimises

$$\min_{a,b,\rho,m,\sigma}\sum_i[w(k_i)-w_i]^2,$$

subject to $b\ge0$, $-1<\rho<1$, and $\sigma>0$. These constraints make the
parameterisation well-defined but do not by themselves guarantee global
no-arbitrage.

## Worked numbers

Take $a=0.02$, $b=0.18$, $\rho=-0.25$, $m=0.01$, $\sigma=0.30$, and $k=0$.
Then $k-m=-0.01$, $\sqrt{(-0.01)^2+0.30^2}=0.3001666204$, and the bracket is
$(-0.25)(-0.01)+0.3001666204=0.3026666204$. Hence
$w(0)=0.02+0.18(0.3026666204)=0.0744799917$.

## Pitfalls and code bridge

A fitted smile is not automatically arbitrage-free and interpolation can create
new violations. Use `SVIParameters`, `calibrate_raw_svi`, and
`diagnose_static_arbitrage`; record the finite grid and tolerance.
