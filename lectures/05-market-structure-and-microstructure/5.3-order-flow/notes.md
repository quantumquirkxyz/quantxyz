# 5.3 Order flow

## Signed trades

For trades (j=1,\ldots,n), define (s_j=+1) for buyer-initiated and
(s_j=-1) for seller-initiated flow. Signed volume and normalized imbalance
are

$$
V^{signed}=\sum_j s_jq_j,\qquad
I_V=\frac{V^{signed}}{\sum_jq_j}.
$$

With buys of (2) and (1) units and a sell of (3), signed volume is
(2+1-3=0), total volume is (6), and (I_V=0/6=0).

## Top-of-book OFI

For consecutive quotes, a bid price improvement contributes current bid size;
a bid deterioration contributes negative previous bid size; an unchanged bid
contributes the size difference. The ask contribution is sign-reversed because
more ask supply is sell pressure. The package implements this event-local
definition in `order_flow.py`.

OFI is a measurement of order-book changes, not a universal return predictor.
Trade classification, aggregation horizon, and quote synchronization must be
documented in an empirical study.
