# Liquidity metrics: spread, depth, and impact

## Assumptions

The book is a deterministic snapshot, quantities are positive, and prices are
quote currency per asset. These metrics describe the snapshot and do not imply
that displayed liquidity will remain available.

For best bid $b=99$ and ask $a=101$, midpoint $m=(a+b)/2=100$ and quoted
spread $s=a-b=2$. The relative spread is $s/m=0.02$. If bid and ask sizes are
$q_b=4$ and $q_a=6$, imbalance is

$$I=\frac{q_b-q_a}{q_b+q_a}=\frac{4-6}{10}=-0.2.$$

For a market buy consuming $(2,3)$ units at prices $(101,102)$, notional is
$2(101)+3(102)=508$ and quantity is $5$. Thus VWAP is
$508/5=101.6$, with implementation shortfall relative to midpoint
$101.6-100=1.6$ quote currency per asset.

## References

O'Hara, M. (1995). *Market Microstructure Theory*. Blackwell.
## Wave 5 deepening: an auditable derivation

This extension treats **Liquidity metrics: spread, depth, and impact** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 05-market-structure-and-microstructure. The example uses synthetic inputs and is not a claim about observed prices for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Complete arithmetic

1. Write the input values before applying an operation for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
3. Evaluate the numerator and denominator separately when division is present for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
$$

The equality is a parity check between the written derivation and the executable calculation for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
It should be rerun after changing a parameter, because a stale output is not evidence for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `9` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `10` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `11` (lesson `05-market-structure-and-microstructure`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `12` (lesson `05-market-structure-and-microstructure`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `13` (lesson `05-market-structure-and-microstructure`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `14` (lesson `05-market-structure-and-microstructure`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `15` (lesson `05-market-structure-and-microstructure`).

8. A second implementation should reproduce the same result without copying the displayed answer for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `16` (lesson `05-market-structure-and-microstructure`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
If observations overlap across train and test sets, the apparent precision may be leakage for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
If a model is calibrated on synthetic data only, external validity remains untested for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

## Comparing liquidity measures without mixing estimands

Quoted spread, effective spread, realized spread, and price impact answer
different questions.  With execution price (P_e), midpoint (M_t), signed
direction (q\in\{-1,+1\}), and size (Q), the effective spread per unit is

$$
s_{\mathrm{eff}}=2q(P_e-M_t).
$$

The factor two expresses the round-trip cost relative to the midpoint.  A buy
above the midpoint and a sell below it both produce a positive cost.  VWAP is a
size-weighted execution average, not a liquidity score by itself; it must be
compared with a decision price and a stated benchmark.

For a benchmark (P_0), implementation shortfall for a buy is

$$
IS=\sum_i q_iP_i-P_0\sum_iq_i+\text{fees}+\text{opportunity cost},
$$

with the sign convention documented before aggregation.  Opportunity cost for
unfilled quantity is a separate term and should not be silently folded into the
filled VWAP.  This distinction is essential when comparing a patient limit order
with an aggressive market order.

A useful decomposition separates half-spread, transient impact, permanent
impact, and latency/adverse-selection cost.  Realized spread measured after a
holding horizon can be negative when the counterparty is informed; that is not a
calculation error but evidence that the execution price was favorable to the
other side after the quote moved.

Liquidity estimates are conditional on time, direction, size, venue, and market
state.  Averaging across calm and stressed periods can hide the convex response
of impact to order size.  Report the distribution, not just the mean, and retain
the units: dollars per share, basis points of notional, and shares per second
are not interchangeable.

The falsification test is to replay the same parent order under alternative
arrival times and queue assumptions.  If the claimed improvement disappears
when timestamps are shifted to decision time, it was a timing artifact.  If it
disappears after fees and partial fills, it was not an executable edge.
## Wave 5 deepening: an auditable derivation

This extension treats **Liquidity metrics: spread, depth, and impact** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 05-market-structure-and-microstructure. The example uses synthetic inputs and is not a claim about observed prices for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Complete arithmetic

1. Write the input values before applying an operation for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
3. Evaluate the numerator and denominator separately when division is present for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
$$

The equality is a parity check between the written derivation and the executable calculation for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
It should be rerun after changing a parameter, because a stale output is not evidence for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `3` (lesson `05-market-structure-and-microstructure`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `4` (lesson `05-market-structure-and-microstructure`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `5` (lesson `05-market-structure-and-microstructure`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `6` (lesson `05-market-structure-and-microstructure`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `7` (lesson `05-market-structure-and-microstructure`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `8` (lesson `05-market-structure-and-microstructure`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `9` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

8. A second implementation should reproduce the same result without copying the displayed answer for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
For this lesson, the relevant audit index is `10` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
If observations overlap across train and test sets, the apparent precision may be leakage for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
If a model is calibrated on synthetic data only, external validity remains untested for `05-market-structure-and-microstructure` (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `05-market-structure-and-microstructure`) (lesson `lectures-05-market-structure-and-microstructure-notes-02-liquidity-metrics`).
