# 5.1 Market structure

## Scope and assumptions

Markets combine a venue, participants, an allocation rule, and a time
priority rule. This note uses a continuous limit-order market with displayed
orders, one instrument, and prices quoted in currency units per asset unit.
It does not assume that a displayed quote will remain available.

## Primary quantities

For best bid (b), best ask (a), and midpoint (m),

$$m=\frac{a+b}{2},\qquad s=a-b,\qquad s_{rel}=\frac{s}{m}.$$

If (b=99.0) and (a=101.0), then (m=100.0), (s=2.0), and
(s_{rel}=0.02=2\%\). A market buy that executes above (m) pays a positive
cost relative to the decision benchmark; a sell below (m) has the symmetric
cost.

## Auctions versus continuous trading

An auction collects executable interest and selects a clearing price according
to the venue's rule. Continuous trading matches arriving orders immediately
when their prices cross. The same order can therefore have different fill
probability and price risk under the two mechanisms. A research dataset must
record the venue and matching convention before interpreting a spread or fill.

## Worked checkpoint

With (b=49), (a=51), the midpoint is
(m=(49+51)/2=50), the spread is (2), and relative spread is (2/50=0.04).
The result is dimensionless only after dividing by the midpoint.

## Research boundary

Spread compression is not automatically a lower trading cost: queue priority,
fees, adverse selection, and market impact can dominate the quoted spread.
