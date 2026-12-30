# 5.7 Market-data replay

## Event contract

Every event needs an instrument, venue, timezone-aware event time, sequence,
and payload. A snapshot is authoritative. A delta is applied only when its
sequence is the expected successor of the last accepted delta.

## Failure handling

Duplicates are observable and must not be applied twice. A stale timestamp is
not silently reordered. A sequence gap means the post-gap book is unknown;
the safe policy is to reject later deltas until a new snapshot arrives.
Crossed books are also observable data-quality failures, not valid economic
states to hide.

## Reproducibility

Replay should be deterministic: the same event list, policies, and initial
state must produce the same observations and final levels. The notebook uses
synthetic events and records accepted, duplicate, and gap outcomes.
