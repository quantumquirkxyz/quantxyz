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
