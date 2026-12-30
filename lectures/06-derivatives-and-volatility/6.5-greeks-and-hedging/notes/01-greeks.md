# 6.5 Greeks and hedging intuition

## Intuition and prerequisites

Greeks are partial derivatives of price. Delta measures spot exposure, gamma
measures curvature, vega measures volatility exposure, theta measures calendar
decay, and rho measures rate exposure.

```mermaid
flowchart LR
    Inputs[Spot, vol, time, rate] --> Price[Option value]
    Price --> Sensitivities[First and second derivatives]
    Sensitivities --> Hedge[Risk report and hedge]
```

## Definitions and assumptions

For a call, $\Delta=\partial V/\partial S$, $\Gamma=\partial^2V/\partial S^2$,
and $\mathrm{Vega}=\partial V/\partial\sigma$. Desk theta is
$\partial V/\partial t=-\partial V/\partial T$.

## Derivation

The second-order spot expansion is

$$V(S+\Delta S)-V(S)\approx\Delta\Delta S+\tfrac12\Gamma(\Delta S)^2.$$

The linear hedge removes the first term. Gamma remains, so discrete hedging
cannot eliminate all P&L when spot moves between rebalances.

## Worked numbers

At-the-money with $S=K=100$, $T=1$, $r=0.05$, and $\sigma=0.2$, the closed form
gives $\Delta=0.6368306512$ and $\Gamma=0.0187620173$. For $\Delta S=2$, the
second-order curvature contribution is
$0.5(0.0187620173)(2)^2=0.0375240346$ price units.

## Pitfalls and code bridge

Vega is commonly quoted per one volatility point or per 100 percentage points;
the code returns per unit volatility. Use `black_scholes_greeks` and
`black_scholes_vanna_volga` in the Greek tests.
