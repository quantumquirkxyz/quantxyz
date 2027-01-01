# ADR 0006: Remediation seams and reproducibility contracts

- Status: Accepted
- Date: 2027-01-01

## Context

QuantXYZ combines educational examples with reusable quantitative primitives.
Several correctness rules were implicit: event liquidity could be reused by
multiple orders, loss limits had no explicit capital baseline, and data
observability ignored local ingestion latency.

## Decision

Keep the existing public modules and place these rules behind their current
interfaces:

- the event engine owns one shared liquidity budget per market event;
- position snapshots carry the initial-equity reference and represent
  non-positive-peak drawdown as undefined;
- point-in-time visibility uses the later of publication and ingestion;
- dataset identity uses versioned, type-aware canonical JSON;
- deduplication uses explicit source priority and rejects equal-priority
  conflicting values.

The implementation remains deterministic and research-only. No live execution
or custody capability is introduced.

## Alternatives considered

- Allocating liquidity independently per order was rejected because it violates
  the conservation invariant.
- Comparing equity with zero for every run was rejected because it ignores the
  configured initial capital.
- Delimiter-based hashing was rejected because type and framing information can
  collapse.
- Silent conflict resolution was rejected because it destroys provenance.

## Consequences

The interfaces remain small for ordinary callers. Consumers of
`PositionSnapshot.drawdown` must handle `None` when a percentage denominator is
not meaningful, and multi-source data callers should provide `source_priority`
when precedence matters.
