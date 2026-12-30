# 6.6 Discrete delta hedging error

## Intuition and prerequisites

Continuous delta hedging is an ideal limit. A real hedge rebalances at discrete
times, so gamma, volatility mismatch, jumps, and costs leave residual P&L.

```mermaid
flowchart TD
    Start[Sell option] --> Delta[Compute delta]
    Delta --> Move[Underlying moves]
    Move --> Rebalance[Rebalance after a finite interval]
    Rebalance --> Residual[Residual P and L]
```

## Definitions and assumptions

For a short call, hold $\Delta_0$ shares and finance the remainder in cash.
Over $\Delta t$, the cash account grows at $e^{r\Delta t}$ and the hedge
portfolio is marked against the new option value.

## Derivation

If $C_0$ is the option value and $B_0=C_0-\Delta_0S_0$, then the hedge P&L is

$$\Pi_{\Delta t}=B_0e^{r\Delta t}+\Delta_0S_{\Delta t}-C_{\Delta t}.$$

Taylor expansion leaves approximately
$-\tfrac12\Gamma[(\Delta S)^2-\sigma^2S^2\Delta t]$ after the model's theta
and financing terms cancel.

## Worked numbers

For $S_0=100$, $S_{\Delta t}=102$, $K=100$, $T=1$, $\Delta t=1/252$,
$r=0.03$, and $\sigma=0.2$, the implementation computes a finite residual
from the exact BSM values. The sign cannot be inferred from gamma alone because
the realised move and time decay both enter the expression.

## Pitfalls and code bridge

A historical hedge P&L is not an arbitrage proof. Include spread, fees, market
impact, and jump risk before making a live claim. Use
`one_step_delta_hedge_pnl` in `src/quantxyz/pricing/hedging.py`.
