# 5.2 Limit-order-book mechanics

## State representation

At sequence (k), a book is a set of price levels ((p_i,q_i)) on each
side. A snapshot replaces the state. A delta sets one level to an absolute
size; a zero-size delta removes it. This distinction matters because a delta
of (2) is not necessarily an increment of (+2).

## Depth consumption and VWAP

For a buy consuming ask levels ordered from the best ask, take

$$
x_i=\min\left(q_i,Q-\sum_{j<i}x_j\right),\qquad
VWAP=\frac{\sum_i p_ix_i}{\sum_i x_i}.
$$

For (Q=5) and asks ((101,2),(102,4)), (x_1=2), (x_2=3). Notional is
(2(101)+3(102)=508), so (VWAP=508/5=101.6). Only (5) units are
claimed filled; unobserved depth is never fabricated.

## Invariants

Bid prices must be ordered high to low and ask prices low to high. A valid
non-crossed book has (best\ bid < best\ ask). Sequence gaps require a
new authoritative snapshot before applying later deltas.
