# ADR 0007: Explicit event order and empirical tail semantics

- Status: Accepted
- Date: 2027-01-01

## Context

Backtest events can share timestamps, while historical risk samples can have
ties at the VaR boundary or a non-integral tail mass. Ordering by price is not a
market chronology, and selecting all observations below an interpolated cutoff
does not implement a well-defined finite-sample Expected Shortfall.

## Decision

- Market events may carry an explicit non-negative `sequence`; when absent,
  input order is the declared chronology and the engine does not infer order
  from price or available quantity.
- Orders use `priority` and optional `sequence` for deterministic FIFO-like
  allocation. Equal-priority orders without sequence retain input order and
  this limitation is documented.
- Losses are `max(-PnL, 0)`. VaR is the linear-interpolated confidence quantile
  of losses. Expected Shortfall averages the upper tail with fractional mass at
  the boundary, using tail mass `n(1-confidence)`.

## Consequences

Synthetic or recorded feeds should populate sequence identifiers whenever
multiple events share a timestamp. The risk convention is shared by standalone
portfolio metrics and the integrated research pipeline. These definitions are
research semantics, not evidence of live-trading validity.
