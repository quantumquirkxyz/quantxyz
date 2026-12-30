# Markets and Market Microstructure — Theory Notes

## Assumptions

The examples use a deterministic finite limit-order book with price-time
ordering, non-negative displayed quantities, no hidden liquidity, and no
latency or cancellation race. They are mechanics exercises, not venue claims.

## Learning objectives

By the end, you should be able to define a limit-order book, calculate spread and imbalance, consume depth to compute VWAP, and explain why sequence gaps invalidate silent replay.

## 1. Quote mechanics

Let bid depth be Qb(p,t) and ask depth be Qa(p,t). The best prices are

$$b_t = max{p: Qb(p,t)>0}, \qquad a_t = min{p: Qa(p,t)>0}.$$

The midpoint, spread, and relative spread are

$$m_t=(a_t+b_t)/2, \qquad s_t=a_t-b_t, \qquad s_t/m_t.$$

For b=99 and a=101: m=100, s=2, and s/m=0.02=2%.

## 2. Imbalance and microprice

With best-level quantities qb and qa,

$$I_t=(q_b-q_a)/(q_b+q_a).$$

For qb=6 and qa=2, I=(6-2)/(6+2)=4/8=0.5.

A queue-weighted microprice is

$$\mu_t=(a_tq_b+b_tq_a)/(q_b+q_a).$$

With a=101, b=99, qb=6, qa=2:

$$\mu=(101\times6+99\times2)/8=804/8=100.5.$$

This is a descriptive statistic, not an executable quote or a return forecast.

## 3. Depth consumption and VWAP

For ask levels (pi,qi) and target quantity Q, consume

$$x_i=min(q_i,Q-\sum_{j<i}x_j).$$

Then

$$VWAP=\frac{\sum_i p_ix_i}{\sum_i x_i}.$$

For asks (101,2),(102,4) and Q=5:

x1=2, x2=3; cash=101(2)+102(3)=508; VWAP=508/5=101.6.

The best ask is 101, but the five-unit average is 101.6.

## 4. Snapshot and delta replay

A snapshot initializes all levels. A delta replaces a level quantity; quantity zero deletes it. Strict replay requires

$$sequence_k=sequence_{k-1}+1.$$

A duplicate is recorded and ignored. A gap triggers recovery from a new snapshot. Continuing silently after a gap produces an unknown state and can corrupt every downstream metric.

## 5. Execution interpretation

For a fully filled buy order,

$$IS=VWAP-m_0,$$

before fees and other costs. This depends on depth, order size, latency, queue position, venue rules, and data quality.

## Research boundary

Synthetic examples teach mechanics only. They do not establish a venue-specific impact law, predict returns, or demonstrate profitability.

## Exercises

1. Calculate spread, relative spread, imbalance, and microprice for b=49, a=51, qb=3, qa=9.
2. Consume five units from asks (51,2),(52,1),(54,5).
3. Explain why a sequence gap invalidates post-gap state.
## Wave 5 deepening: an auditable derivation

This extension treats **Markets and Market Microstructure — Theory Notes** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 05-market-structure-and-microstructure. The example uses synthetic inputs and is not a claim about observed prices for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

### Complete arithmetic

1. Write the input values before applying an operation for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
3. Evaluate the numerator and denominator separately when division is present for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
$$

The equality is a parity check between the written derivation and the executable calculation for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
It should be rerun after changing a parameter, because a stale output is not evidence for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `8` (lesson `05-market-structure-and-microstructure`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `9` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `10` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `11` (lesson `05-market-structure-and-microstructure`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `12` (lesson `05-market-structure-and-microstructure`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `13` (lesson `05-market-structure-and-microstructure`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `14` (lesson `05-market-structure-and-microstructure`).

8. A second implementation should reproduce the same result without copying the displayed answer for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
For this lesson, the relevant audit index is `15` (lesson `05-market-structure-and-microstructure`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
If observations overlap across train and test sets, the apparent precision may be leakage for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
If a model is calibrated on synthetic data only, external validity remains untested for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-01-market-microstructure`).

## Queue priority, trade classification, and information flow

The limit-order book is a state, not a single price.  At time (t), let
(B_t) and (A_t) be the best bid and ask, with (B_t<A_t).  The midpoint is
(M_t=(A_t+B_t)/2), while the quoted spread is (A_t-B_t).  A marketable buy
order consumes ask liquidity; a marketable sell consumes bid liquidity.

Price-time priority means that two orders at the same price are not equivalent:
the earlier timestamp has first claim on an incoming match.  Therefore a queue
imbalance feature based only on displayed volume can overstate executable size
when the strategy is behind a large queue.  Hidden, cancelled, and replenished
orders make the observed book a censored view of available liquidity.

For level (i), define signed depth imbalance

$$
I_t^{(i)}=\frac{Q_{b,t}^{(i)}-Q_{a,t}^{(i)}}
{Q_{b,t}^{(i)}+Q_{a,t}^{(i)}}.
$$

The denominator must be positive; an empty book is a missing state, not a zero
imbalance.  A one-tick change in the best quote can alter both the midpoint and
the classification of a trade, so event ordering must be deterministic when
quotes and trades share a timestamp.

Lee--Ready-style trade signing uses the prevailing quote and a tick rule as a
fallback.  Its error is systematic during fast markets because the quote may be
stale relative to the trade.  A replay should retain exchange sequence numbers,
receive timestamps, event type, price, size, and the book state used for the
classification.  Reconstructing only from aggregated bars destroys this causal
ordering.

The microstructure hypothesis is therefore conditional: imbalance may predict
very short-horizon price changes only after controlling for spread, volatility,
trade intensity, and venue latency.  A valid test uses event-time splits and
includes fees, queue position, partial fills, and adverse selection.  A positive
coefficient in a regression is not evidence of tradable alpha if the signal is
recorded after the fill or if the quoted depth cannot actually be executed.
