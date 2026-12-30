# 5.6 Execution algorithms

## TWAP

Time-weighted average price execution divides a target (Q) into (K) equal
child orders: (q_k=Q/K). For (Q=12) and (K=4), each child is (3) units.
TWAP is simple but ignores volume curves and queue conditions.

## Participation of volume

With participation rate ρ and observed market volume (v_t), a child order is

$$q_t=\min(Q_{remaining},\rho v_t).$$

The schedule may finish early if market volume is high or fail to complete if
volume is low. Both outcomes must be reported.

## Controls

An execution engine needs a maximum participation rate, price collars,
stale-data handling, cancellation policy, and a kill switch. An algorithmic
schedule is not a guarantee of fill or price.
