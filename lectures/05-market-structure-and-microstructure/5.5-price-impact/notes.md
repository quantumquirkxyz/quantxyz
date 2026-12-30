# 5.5 Price impact

## Definition

Price impact is the price movement associated with an order, conditional on a
chosen benchmark and horizon. For a buy, a simple temporary-impact estimate is

$$\Delta P=P_{execution}-P_{benchmark}.$$

It is not the same as spread: spread is a contemporaneous quote property,
whereas impact depends on order size, urgency, liquidity, and the horizon used
to observe the post-trade price.

## Implementation shortfall

For buy fills (P_i) with quantities (q_i) and decision price (P_0),

$$IS=\frac{\sum_iP_iq_i}{\sum_iq_i}-P_0.$$

If (P_0=100), fills are (101) for (2) and (102) for (3), then
(VWAP=(202+306)/5=101.6), so (IS=1.6) USD/unit before fees.

An empirical impact result requires controls for market movement, order-side,
venue, participation rate, and costs. Synthetic arithmetic cannot establish a
causal impact law.
