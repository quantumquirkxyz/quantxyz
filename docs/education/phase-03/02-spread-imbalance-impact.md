# Phase 3 — Spread, imbalance, and price impact

## Assumptions

Consider one non-crossed top-of-book snapshot with best bid (b), best ask
(a), bid depth (q_b), and ask depth (q_a). Assume (0<b\le a),
(q_b,q_a\ge0), and (q_b+q_a>0). Prices and quantities use consistent
units. These are state descriptors; no return-prediction claim follows from
their definitions.

## Definitions

The quoted spread, midpoint, and relative spread are

\[
s=a-b,\qquad m=\frac{a+b}{2},\qquad s_{rel}=\frac{s}{m}.
\]

The top-level imbalance is

\[
I=\frac{q_b-q_a}{q_b+q_a}.
\]

The depth-weighted microprice is

\[
p_\mu=\frac{a q_b+b q_a}{q_b+q_a}.
\]

The microprice is closer to the ask when bid depth is larger, because a larger
bid queue can be interpreted descriptively as greater support for an upward
next-price move under a particular microstructure model. That interpretation is
an assumption, not an identity.

## Complete numerical calculation

Take (b=100.00), (a=100.10), (q_b=30), and (q_a=10).

1. Spread:

   \[
   s=100.10-100.00=0.10.
   \]

2. Midpoint:

   \[
   m=(100.10+100.00)/2=100.05.
   \]

3. Relative spread:

   \[
   s_{rel}=0.10/100.05\approx0.0009995
   \]

   or approximately (0.09995\%).

4. Imbalance:

   \[
   I=(30-10)/(30+10)=20/40=0.5.
   \]

5. Microprice:

   \[
   p_\mu=(100.10\times30+100.00\times10)/40
         =(3003+1000)/40=100.075.
   \]

The microprice is (0.025) above the midpoint. Algebraically,

\[
p_\mu-m=\frac{s}{2}I=\frac{0.10}{2}(0.5)=0.025.
\]

This identity is a useful implementation check. It also shows that
(p_\mu\in[b,a]) and (|I|\le1) under the stated assumptions.

## Descriptive price impact

For an aggressive buy of quantity (x>0), define the execution VWAP from the
ask-side levels consumed by the order as

\[
\operatorname{VWAP}(x)=\frac{\sum_j p_j x_j}{\sum_j x_j},
\qquad \sum_jx_j=x.
\]

One simple implementation shortfall relative to the midpoint is

\[
\operatorname{IS}_{buy}(x)=\operatorname{VWAP}(x)-m.
\]

For a sell, use (m-\operatorname{VWAP}_{sell}(x)), so positive values mean
more adverse execution in both directions. This is an execution-cost measure,
not the causal price impact of the order. Causal impact requires a counterfactual
benchmark and a design that addresses market-wide contemporaneous movement.

### Two-level calculation

Suppose ask levels are ((100.10,5)) and ((100.20,10)), and a buy consumes
(x=8) units. It takes (5) at (100.10) and (3) at (100.20):

\[
\operatorname{VWAP}(8)=\frac{5(100.10)+3(100.20)}{8}
 =\frac{500.5+300.6}{8}=100.1375.
\]

With midpoint (m=100.05):

\[
\operatorname{IS}_{buy}(8)=100.1375-100.05=0.0875
\]

quote-currency units per base unit. The top-of-book spread alone would have
cost (a-m=0.05); the additional (0.0375) arises from walking the book.

## Reproducible pseudocode

```text
metrics(bid, ask, bid_size, ask_size):
    assert 0 < bid <= ask
    assert bid_size >= 0 and ask_size >= 0
    assert bid_size + ask_size > 0
    midpoint = (bid + ask) / 2
    spread = ask - bid
    relative_spread = spread / midpoint
    imbalance = (bid_size - ask_size) / (bid_size + ask_size)
    microprice = (ask * bid_size + bid * ask_size) / (bid_size + ask_size)
    assert abs((microprice - midpoint) - spread * imbalance / 2) <= tolerance
    return spread, relative_spread, imbalance, microprice

buy_vwap(levels, quantity):
    remaining = quantity
    notional = 0
    for price, displayed in levels sorted by ascending price:
        take = min(remaining, displayed)
        notional += take * price
        remaining -= take
        if remaining == 0:
            return notional / quantity
    raise InsufficientDisplayedLiquidity
```

## Failure modes

Displayed depth can omit hidden liquidity, venue fragmentation, queue priority,
latency, cancellations during transit, and fees. Therefore a backtest must use
timestamped executable data, explicit fill rules, and costs. It must not replace
these controls with a claim that a low spread or high imbalance is inherently an
edge.

