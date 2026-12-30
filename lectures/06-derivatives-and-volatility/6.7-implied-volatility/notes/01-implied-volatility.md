# 6.7 Implied-volatility inversion

## Intuition and prerequisites

Implied volatility is the model parameter that reproduces an option price. It
is a quote transformation, not a direct physical forecast of future variance.

```mermaid
flowchart LR
    Quote[Option price] --> Residual[Model price minus quote]
    Residual --> Solver[Bisection or Newton]
    Solver --> Sigma[Implied volatility]
```

## Definitions and assumptions

Let $f(\sigma)=V_{BS}(\sigma)-V_{mkt}$. For a valid European quote inside the
model bounds and $T>0$, BSM price is increasing in $\sigma$ and vega is positive.

## Derivation

Bisection maintains $f(\sigma_L)\le0\le f(\sigma_U)$ and sets
$\sigma_M=(\sigma_L+\sigma_U)/2$. Newton follows from

$$\sigma_{n+1}=\sigma_n-\frac{f(\sigma_n)}{f'(\sigma_n)},
\qquad f'(\sigma)=\mathrm{Vega}(\sigma).$$

The implementation uses Newton when the candidate remains inside the bracket;
otherwise it takes the bracket midpoint.

## Worked numbers

For the synthetic call price $10.4505835722$, a $0.30$ initial guess gives
$f(0.30)=3.7806712138$ and vega $37.9432933117$. Therefore
$\sigma_1=0.30-3.7806712138/37.9432933117=0.2003599613$. Repeating produces
$0.2000000169$ and then $0.2000000000$.

## Pitfalls and code bridge

Near expiry or deep out-of-the-money, vega can be small. Never fit an invalid
quote by widening bounds without recording the reason. Use
`implied_volatility_newton` in `src/quantxyz/pricing/volatility.py`.
