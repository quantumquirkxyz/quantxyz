# 13.4 Capstone contract: synthetic limit-order-book execution

## Intuition and definition

Execution research compares a schedule against a benchmark while accounting for
spread, fees, and impact. Implementation shortfall is

$$IS=\text{actual cost}-\text{decision price cost}.$$

For a buy order of $q$ units, decision price $p_0$, and fills $(q_i,p_i)$,
$IS=\sum_iq_ip_i-qp_0+\text{fees}$.

## Complete numbers

Buy $q=10$ at decision price $100$. Fill five at $100.10$ and five at
$100.30$; actual cost is $5(100.10)+5(100.30)=1002$. Decision cost is
$10(100)=1000$. With a fee of $0.50$, $IS=1002-1000+0.50=2.50$.

## Python parity check

```python
actual = 5 * 100.10 + 5 * 100.30
shortfall = actual - 10 * 100.0 + 0.50
assert abs(shortfall - 2.50) < 1e-12
```

## Limitations

Synthetic books do not reproduce queue position, cancellations, latency, or
adversarial order flow. The benchmark must expose these assumptions.
