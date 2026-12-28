# Phase 3 — Limit-order-book event taxonomy

## Purpose

This note defines a minimal, auditable event vocabulary for a limit-order book
(LOB). It is an educational data contract, not an exchange-specific parser and
not a trading signal. A production adapter must map the venue's native message
types into this vocabulary and retain the original message for provenance.

## Assumptions and units

- Event timestamps are timezone-aware and are recorded in nanoseconds or another
  explicitly documented integer unit.
- `price` is quote currency per base unit; `quantity` is base units.
- A price level is identified by `(venue, instrument, side, price)`.
- Sequence numbers are venue- or feed-defined and are not assumed to be global.
- The book is reconstructed in event order; events are never silently sorted,
  deduplicated, or repaired.
- A snapshot is authoritative at its sequence number. A delta is applied only
  when its sequence relationship is valid according to the feed specification.

## Canonical event taxonomy

| Event | State transition | Required fields | Main invariant |
| --- | --- | --- | --- |
| `snapshot` | Replace the known book state | sequence, timestamp, bid/ask levels | Every level has positive quantity and valid price |
| `add` | Increase a level's displayed quantity | side, price, quantity | Quantity is strictly positive |
| `cancel` | Decrease a level's displayed quantity | side, price, quantity | Quantity removed cannot exceed displayed quantity |
| `execute` | Remove displayed quantity due to a match | side, price, quantity | The executed level must exist in the local state |
| `replace` | Atomically remove one level and add another | old and new level fields | Both sub-transitions are validated |
| `trade` | Record a matched transaction | price, quantity, aggressor side if known | Trade data is not automatically a book delta |
| `heartbeat` | No book-state change | sequence or timestamp | Used for liveness, not pricing |

The distinction between `execute` and `trade` matters: a trade feed may report
the transaction without providing enough information to reconstruct displayed
depth. Conversely, an order-book feed may report an execution delta without
providing the full trade side classification.

## State transition equations

Let (Q_t(s,p)ge 0) be displayed quantity at time (t), for side (s) and
price (p). For an `add` event of size (x>0):

\[
Q_{t+1}(s,p)=Q_t(s,p)+x.
\]

For a `cancel` or `execute` event of size (x>0):

\[
Q_{t+1}(s,p)=Q_t(s,p)-x,
\qquad 0<x\le Q_t(s,p).
\]

If the result is zero, the level may be removed from the sparse representation.
Any negative result is a data-integrity error, not a reason to clamp the value
to zero.

For a `replace` event, validate and apply the removal and insertion as one
transaction. If either validation fails, retain the previous state and emit a
diagnostic containing the sequence number and event identifier.

## Sequence and gap policy

For consecutive events with sequences (n_t) and (n_{t+1}), a strict feed
expects:

\[
n_{t+1}=n_t+1.
\]

If (n_{t+1}>n_t+1), the local book has an unknown interval and must be marked
`stale` until a trusted snapshot is loaded. If (n_{t+1}\le n_t), the event is
duplicate or out of order and must not mutate state. The correct recovery
depends on the venue; this document intentionally does not invent a recovery
rule.

## Reproducible pseudocode

```text
apply(event, state):
    require event.sequence is an integer
    require event.timestamp is timezone-aware

    if state.last_sequence is not None:
        if event.sequence <= state.last_sequence:
            return diagnostic("duplicate_or_out_of_order", state)
        if event.sequence != state.last_sequence + 1 and event.kind != "snapshot":
            return diagnostic("sequence_gap", mark_stale(state))

    candidate = copy(state)

    if event.kind == "snapshot":
        candidate.levels = validate_snapshot(event.levels)
    else if event.kind in {"add", "cancel", "execute"}:
        validate_positive_price_and_quantity(event)
        candidate.levels = apply_level_delta(candidate.levels, event)
    else if event.kind == "replace":
        candidate.levels = apply_atomic_replace(candidate.levels, event)
    else if event.kind in {"trade", "heartbeat"}:
        pass  # no displayed-depth mutation
    else:
        return diagnostic("unknown_event_kind", state)

    candidate.last_sequence = event.sequence
    candidate.last_timestamp = event.timestamp
    return candidate
```

## Worked example

Suppose the bid level at (100.00) contains (8) units and the ask level at
(100.10) contains (5) units.

1. `add(bid, 100.00, 2)` gives (Q=8+2=10).
2. `execute(bid, 100.00, 3)` gives (Q=10-3=7).
3. `cancel(bid, 100.00, 8)` is rejected because (8>7); the state remains
   (Q=7).
4. A later event with sequence (n+2) after sequence (n) marks the stream
   stale unless it is a trusted snapshot.

The rejected cancellation must be visible in diagnostics. Silently correcting
it would make later depth, imbalance, and impact calculations irreproducible.

## Research boundary

This taxonomy supports descriptive reconstruction and replay. It does not
establish that any event, imbalance, or queue change predicts returns. A study
of predictive content must specify a point-in-time dataset, event-to-label
clock, benchmark, costs, multiple-testing controls, and an untouched test set.

