# 6.3 The BSM PDE with and without dividends

## Intuition and prerequisites

The PDE is a local statement about how an option value changes with time and
spot. It follows from cancelling the random component of an option-plus-stock
portfolio. Prerequisites are Itô's lemma and a first-order hedge.

```mermaid
flowchart LR
    SDE[Spot SDE] --> Ito[Itô expansion]
    Ito --> Hedge[Delta hedge]
    Hedge --> PDE[No-dividend or dividend PDE]
```

## Definitions and assumptions

Assume $dS_t=\mu S_tdt+\sigma S_tdW_t$, constant $r$ and $\sigma$, frictionless
continuous trading, and a smooth European value $V(t,S)$. A continuous yield
$q$ is paid on the stock.

## Derivation

Itô gives

$$dV=(V_t+\mu SV_S+\tfrac12\sigma^2S^2V_{SS})dt+\sigma SV_SdW_t.$$

For $\Pi=-V+V_SS$, the diffusion cancels. Without dividends,
$d\Pi=(-V_t-\tfrac12\sigma^2S^2V_{SS})dt$ and $d\Pi=r(-V+SV_S)dt$.
Rearranging gives

$$V_t+\tfrac12\sigma^2S^2V_{SS}+rSV_S-rV=0.$$

With stock income $qSdt$, the hedged portfolio
$d\Pi=-dV+V_SdS$ receives the additional drift term $+qSV_Sdt$ before the
terms are rearranged to the left-hand side, so the equation becomes

$$V_t+\tfrac12\sigma^2S^2V_{SS}+(r-q)SV_S-rV=0.$$

## Worked numbers

For a call at $S=100$, $\sigma=0.2$, $r=0.05$, $q=0.01$, and local derivatives
$V_t=-6$, $V_S=0.6$, $V_{SS}=0.02$, the PDE residual is
$-6+0.5(0.04)(10000)(0.02)+0.04(100)(0.6)-0.05V$.
The first three terms are $-6+4+2.4=0.4$, so the equation requires
$0.4-0.05V=0$, hence $V=8$ at this local point.

## Pitfalls and code bridge

Do not use $rSV_S$ when the model includes $q$; use $(r-q)SV_S$. The PDE is a
model equation, not a data identity. The full replication and hedge material is
in Domain 06, sub-track [6.5](../../6.5-greeks-and-hedging/notes/01-greeks.md);
the next link is [6.4](../../6.4-risk-neutral-expectation/notes/01-risk-neutral-expectation.md).
