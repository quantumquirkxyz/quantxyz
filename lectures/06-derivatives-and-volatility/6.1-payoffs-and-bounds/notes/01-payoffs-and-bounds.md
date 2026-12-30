# 6.1 Payoffs, discounting, and no-arbitrage bounds

## Intuition and prerequisites

An option is a contingent claim: its cash flow depends on a future state. This
note needs only algebra, exponentials, and the idea that two portfolios with
the same future cash flow must have the same price today.

```mermaid
flowchart LR
    A[Spot and strike] --> B[Payoff function]
    B --> C[Discount terminal cash flow]
    C --> D[Parity and bounds]
```

## Definitions and assumptions

For spot $S_T$ and strike $K$, a call payoff is

$$C_T=(S_T-K)^+,$$

and a put payoff is $P_T=(K-S_T)^+$. With continuously compounded rate $r$,
the discount factor is $D(0,T)=e^{-rT}$. Assume European exercise, no
transaction costs, and the ability to borrow and lend at $r$.

## Derivation

In every terminal state,

$$C_T+K=S_T+P_T.$$

Multiplying by $e^{-rT}$ and pricing identical cash flows gives

$$C_0+Ke^{-rT}=S_0+P_0,$$

or $C_0-P_0=S_0-Ke^{-rT}$. Since a call payoff is non-negative and no larger
than $S_T$, its price satisfies $0\le C_0\le S_0$. The put satisfies
$0\le P_0\le Ke^{-rT}$.

## Worked numbers

Let $S_0=100$, $K=105$, $r=0.04$, and $T=0.5$. First,
$e^{-rT}=e^{-0.02}=0.9801986733$. The discounted strike is
$105(0.9801986733)=102.9208606965$. Therefore the call lower bound is
$\max(100-102.9208606965,0)=0$, and the put upper bound is $102.9208606965$.

## Pitfalls, code bridge, and next link

Bounds are necessary, not sufficient for a tradable quote after costs. Confusing
$K$ with $Ke^{-rT}$ creates an arbitrage test error. Continue to
[6.2](../../6.2-binomial-trees/notes/01-crr-tree.md); the payoff helpers and BSM
implementation are in `src/quantxyz/pricing`.
