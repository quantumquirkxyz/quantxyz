# Phase 3 — Markets and Microstructure Vertical Slice

## Scope

This slice establishes the first reusable market-data boundary for Phase 3:

- validated `Trade` and top-of-book `Quote` records;
- explicit event-time and sequence-order checks;
- spread, relative spread, midpoint, microprice, and depth-imbalance metrics;
- signed trade notional for descriptive order-flow analysis.

The implementation is deliberately deterministic and data-source agnostic. It does not ingest exchange data, infer trade direction, model queue position, or claim that imbalance predicts returns.

## Data contract

All records require:

- a timezone-aware `event_time`;
- a non-negative integer `sequence`;
- non-empty `venue` and `instrument` identifiers;
- strictly positive trade prices and quantities;
- non-crossed quotes (`bid_price <= ask_price`);
- non-negative displayed sizes, with at least one side non-empty.

Prices are quote-currency units per base unit; quantities and displayed sizes are base units. The current metrics operate on a single top-of-book snapshot and do not account for fees, latency, hidden liquidity, or market impact.

## Ordering policy

`validate_chronological` requires nondecreasing event time and strictly increasing sequence numbers. It never sorts or repairs an event stream. Out-of-order, duplicated, or missing-sequence behavior belongs to a later ingestion layer and must be logged rather than silently corrected.

## Mathematical definitions

For a quote with best bid (b), best ask (a), bid depth (q_b), and ask depth (q_a):

\[
m = \frac{a+b}{2}, \qquad s = a-b, \qquad s_{rel} = \frac{s}{m}.
\]

Top-level order-book imbalance is:

\[
I = \frac{q_b-q_a}{q_b+q_a} \in [-1,1].
\]

The depth-weighted microprice is:

\[
p_\mu = \frac{a q_b + b q_a}{q_b+q_a}.
\]

These are descriptive state variables. Predictive or execution claims require a preregistered protocol, point-in-time data, benchmarks, realistic costs, and an untouched test period.

## Validation

Run from the repository root:

```bash
pytest tests/test_microstructure.py -q
ruff check src/quantxyz/microstructure tests/test_microstructure.py
mypy src/quantxyz/microstructure
```

The tests cover record validation, quote invariants, metric identities, imbalance bounds and antisymmetry, signed trade value, and event ordering failures.

## Next Phase 3 extensions

The next vertical slice should add snapshot-plus-delta order-book reconstruction, duplicate and sequence-gap diagnostics, synthetic feed replay, and data manifests. Those additions must preserve the current rule that market-data corrections are explicit and auditable.
