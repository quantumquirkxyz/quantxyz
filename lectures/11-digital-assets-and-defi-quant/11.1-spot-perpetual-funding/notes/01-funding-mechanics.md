# 11.1 Spot, perpetuals, and funding

## Intuition and definition

A perpetual future has no maturity date, so an exchange uses periodic funding
to keep its mark price near spot. If the funding rate is positive, longs pay
shorts. For notional $N$ and rate $f$, a long's cash flow is $-Nf$.

## Complete numbers

For $N=10{,}000$ and $f=0.0004$, the long pays
$10{,}000\times0.0004=4$ quote units during the interval. A short receives
$+4$. This is cash flow, not a guaranteed trading profit: fees, price changes,
margin, and funding-rate changes remain.

## Python parity check

```python
from quantxyz.crypto.perpetuals import funding_cash_flow

assert funding_cash_flow(10_000.0, 0.0004, long=True) == -4.0
assert funding_cash_flow(10_000.0, 0.0004, long=False) == 4.0
```

## Limitations

Venue formulas differ: some use mark/index premiums, caps, and interest
components. Read the venue specification before using this abstraction.
