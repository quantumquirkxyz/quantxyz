# Data requirements for quantitative validation

No market data is downloaded or treated as evidence by this remediation. The
requirements below are the gate for a future authorized study.

| Requirement | Minimum record | Failure if absent |
| --- | --- | --- |
| Point-in-time identity | Symbol, venue, instrument lifecycle, timestamps, timezone | Look-ahead or survivorship bias |
| Raw provenance | Provider, query/extraction time, license, immutable hash | Result cannot be reproduced |
| Market state | Trades/quotes or a justified bar construction | Costs and execution cannot be estimated |
| Corporate actions | Splits, dividends, delistings, contract rolls as applicable | False returns and stale universe |
| Trading frictions | Fees, spread, slippage, latency, funding/borrow | Inflated net performance |
| Label construction | Decision timestamp, horizon, overlap policy | Leakage in features or labels |
| Universe history | Inclusion/exclusion rules through time | Survivorship and selection bias |
| Missingness | Gap policy and data-quality report | Hidden regime or venue bias |

The study specification must define which fields were available at each
decision time. A convenient post-hoc dataset snapshot is not sufficient when
the research question is historical.

## Split design

Use chronological splits. For overlapping labels, purge observations whose
label interval overlaps the training interval and apply an embargo after the
training boundary. A final untouched test interval must not be used for model
selection or threshold tuning.

## Cost and capacity design

Costs must be expressed in the instrument's units and converted consistently
to portfolio PnL. The study must report turnover, participation, order-size
assumptions, liquidity limits, and the point at which market impact invalidates
the forecast. If these quantities are unavailable, the correct status is
"not ready for empirical claim", not a zero-cost assumption.
