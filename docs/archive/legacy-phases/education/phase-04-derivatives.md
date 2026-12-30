# Phase 4 — Derivatives and Asset Pricing

## Black–Scholes assumptions

For a non-dividend-paying European call under constant (r,sigma),

[
C=S_0N(d_1)-Ke^{-rT}N(d_2),
quad
d_1=rac{ln(S_0/K)+(r+sigma^2/2)T}{sigmasqrt T},
quad d_2=d_1-sigmasqrt T.
]

This is a model under assumptions including frictionless continuous trading, lognormal diffusion, constant parameters and European exercise. It is not a description of all market behavior.

## Implied volatility

Given an observed option price (C^ast), implied volatility solves

[
f(sigma)=C_{BS}(sigma)-C^ast=0.
]

For a valid no-arbitrage price within the model’s attainable range, (f) is monotone in (sigma) because the call vega is positive for (T>0) and (sigma>0). A root finder still needs a bracket, tolerance, iteration limit and explicit handling of invalid prices.

## One-step delta hedge

For a call, a delta hedge holds (Delta=N(d_1)) units of the underlying and finances the position according to the stated cash convention. The next-step P&L must state whether the option is marked to the model, repriced under a new volatility, or settled. Hedging error includes gamma exposure, volatility changes, jumps, discrete rebalancing and costs.

## Competence check

State which Black–Scholes assumption fails when volatility is stochastic, and explain why an implied-volatility surface is evidence of model mismatch rather than a direct measurement of a physical volatility process.
