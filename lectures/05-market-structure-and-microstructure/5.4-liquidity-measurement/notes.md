# 5.4 Liquidity measurement

Liquidity has multiple dimensions: tightness (spread), depth (available
quantity), resilience (replenishment), and immediacy (time to execute).
No single scalar captures all four.

## Effective and realized spread

For a trade price (P_T) and contemporaneous midpoint (M_T), the effective
spread is

$$ES=2|P_T-M_T|.$$

For a buy trade and later midpoint (M_{T+h}), a signed realized-spread
convention is

$$RS=2(P_T-M_{T+h}).$$

Positive (RS) benefits the liquidity provider; negative (RS) indicates
adverse selection under this convention. A sell reverses the sign.

## Depth and partial execution

The price of executing a target quantity is a depth-weighted VWAP, not the
best quote. If depth is insufficient, fill rate and unfilled quantity must be
reported separately.
