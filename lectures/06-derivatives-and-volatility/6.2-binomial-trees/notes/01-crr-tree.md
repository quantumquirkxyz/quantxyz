# 6.2 Binomial trees and risk-neutral pricing

## Intuition and prerequisites

A binomial tree replaces a continuous price path with up and down moves. It is
useful because replication is visible at each node and the tree converges to
BSM as the number of steps increases.

```mermaid
flowchart TD
    S0[Current spot] --> U[Up node]
    S0 --> D[Down node]
    U --> T1[Terminal payoffs]
    D --> T1
```

## Definitions and assumptions

For time step $\Delta t=T/n$, CRR uses $u=e^{\sigma\sqrt{\Delta t}}$ and
$d=u^{-1}$. Under continuous dividend yield $q$, risk-neutral probability is

$$p=\frac{e^{(r-q)\Delta t}-d}{u-d}.$$

The no-arbitrage condition is $0\le p\le1$.

## Derivation

At a node, the discounted conditional value is

$$V=e^{-r\Delta t}[pV_u+(1-p)V_d].$$

At maturity, set $V_{n,j}=\max(S_0u^{n-j}d^j-K,0)$ for a call. Applying the
recursion backward gives the root value; no expectation under the physical
drift is needed.

## Worked numbers

Take $S_0=100$, $K=100$, $T=1$, $r=0.05$, $\sigma=0.20$, and $n=1$. Then
$u=e^{0.2}=1.2214027582$, $d=e^{-0.2}=0.8187307531$, and
$p=(e^{0.05}-d)/(u-d)=0.5774931964$. Terminal call payoffs are
$22.14027582$ and $0$. Thus

$$V_0=e^{-0.05}[0.5774931964(22.14027582)]=12.162284.$$

## Pitfalls and code bridge

The tree price is an approximation and one step can be far from BSM. A
negative or greater-than-one $p$ indicates an invalid discretisation. Compare
steps in the notebook using `crr_european_price` in
`src/quantxyz/pricing/binomial.py`.
