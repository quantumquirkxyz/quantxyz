# Worked problem: LOB execution and implementation shortfall

Buy 20 units against a decision price of $50.00$.
Ten units fill at $50.05$ and ten at $50.20$.
Notional is $10(50.05)+10(50.20)=502.50+502.00=1002.50$.
Decision notional is $20(50)=1000$, so pre-fee shortfall is $2.50$.
Adding a fee of $0.40$ gives all-in implementation shortfall $2.90$.
Per-unit shortfall is $2.90/20=0.145$.
The fill VWAP is $1002.50/20=50.125$.
The price-only VWAP slippage is $0.125$ per unit.

If the best ask displayed only ten units, the second fill consumes the next
level and cannot be modeled as twenty units at $50.05$.
That distinction is the difference between a depth-aware execution model and a
mid-price-only calculation.

```python
fills = [(10.0, 50.05), (10.0, 50.20)]
quantity = sum(q for q, _ in fills)
vwap = sum(q * p for q, p in fills) / quantity
shortfall = sum(q * p for q, p in fills) - quantity * 50.0 + 0.40
assert quantity == 20.0
assert abs(vwap - 50.125) < 1e-12
assert abs(shortfall - 2.90) < 1e-12
```

The replay manifest stores event timestamps, sequence numbers, side, displayed
depth, fee schedule, latency assumption, and unfilled-order policy.
The model card names venue, order-size distribution, queue assumption, and
adverse-selection stress. A benchmark without those fields is not portable.

The decision benchmark is fixed before observing fills.
For a sell order, the sign of shortfall reverses and must be declared.
Partial fills leave residual quantity whose opportunity cost belongs in the metric.
The event sequence is sorted by exchange sequence number, not client receipt time.
Latency is a model input because the book can move before an order arrives.
Replay rejects duplicate sequence numbers unless the feed specification allows them.
Capacity is tested by scaling the order relative to displayed depth.
A favorable fill on one synthetic book cannot establish an execution edge.
The thesis is falsified if improvement vanishes under realistic fees or latency.

The benchmark quantity and sign are fixed in the pre-registration.
The order is tagged with a client identifier for replay.
Depth is measured in shares at each price level.
The feed timezone is UTC and sequence numbers are monotonically increasing.
The simulation records rejected, canceled, and partially filled orders.
Fees are applied by venue and side rather than as a universal constant.
The capacity curve repeats the calculation at 20, 40, and 80 units.
The model card reports sensitivity to latency and queue position.
The provenance digest covers raw events and normalized events separately.
The synthetic example is not evidence of executable alpha.
The answer records the venue fee.
The answer records the event ordering.
The answer records the displayed depth.
The answer records the latency assumption.
The answer records the capacity limitation.
This makes the execution calculation independently auditable.
The benchmark price is explicit.
The fee convention is explicit.
The sequence rule is explicit.
The limitation is explicit.
