# Phase 3 microstructure research

This directory contains research protocols and synthetic fixtures for the
market-data reconstruction layer. No live venue data or performance claim is
included.

## Reconstruction study

The first study checks whether an event stream can be reconstructed
deterministically from an authoritative snapshot followed by absolute-size
deltas.

For an accepted event sequence s_0, s_1, ..., s_n, the replay contract
requires:

s_(i+1) = s_i + 1

for deltas. A snapshot is an explicit reset boundary and may establish a new
sequence. If a delta arrives with s_(i+1) > s_i + 1, the missing interval is
reported. Under the skip_until_snapshot policy, subsequent deltas are rejected
until a new snapshot restores an authoritative state.

## Required data-quality decisions

- Duplicate sequence numbers are never applied twice.
- Event-time regressions are treated as stale input.
- A zero absolute size deletes a price level.
- A crossed book, where best bid is greater than or equal to best ask, is
  rejected by the default policy.
- Prices are ordered descending on bids and ascending on asks.
- Hidden liquidity, queue position, matching priority, and market impact are
  out of scope.

## Synthetic fixture policy

Fixtures must use explicit UTC timestamps, deterministic sequences, and no
external market data. Replace the synthetic manifest only after documenting
venue license, timestamp semantics, correction messages, sequence guarantees,
and redistribution rights.

## Promotion evidence

A real Phase 3 gate additionally requires:

1. venue-specific schema and license review;
2. snapshot-plus-delta replay on a frozen sample;
3. gap, duplicate, stale, and crossed-book counts;
4. deterministic replay hash;
5. independent reproduction;
6. execution-cost analysis with stated assumptions.

The current implementation is a validated software slice, not evidence of
market predictability or executable trading performance.
