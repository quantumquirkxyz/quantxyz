# Phase 8 incident runbook

This runbook is for research runs and paper-trading simulations. It is not a
broker liquidation procedure and does not authorize live trading.

## 1. Incident principles

- Preserve evidence before changing state.
- Separate observation from diagnosis; an alert is not a root cause.
- Prefer a bounded stop or quarantine over silently continuing with unknown
  inputs.
- Record all actions with UTC timestamps and the affected run identifier.
- Do not rewrite an original result after an incident; issue a new correction
  artifact linked to the original.

## 2. Severity

| Severity | Meaning | Default response |
| --- | --- | --- |
| S0 | Suspected data loss, credential exposure, or unsafe live action | Isolate affected systems, preserve logs, escalate immediately. |
| S1 | Reconciliation failure, unknown position, or material integrity failure | Quarantine the run; prohibit promotion; require owner review. |
| S2 | Stale data, threshold breach, or reproducibility mismatch with bounded impact | Pause evaluation, investigate, and document disposition. |
| S3 | Documentation, non-critical metric, or warning issue | Create a ticket and resolve before release. |

The severity is assigned by the operator using context; `monitoring_alerts`
only returns alert codes.

## 3. First fifteen minutes

1. Record `incident_id`, `run_id`, observed time, reporter, and alert code.
2. Capture the current monitoring snapshot, configuration hash, source SHA,
   data-manifest identifier, and environment metadata.
3. Preserve relevant stdout/stderr, order/fill events, input checksums, and
   generated artifacts. Redact secrets and personal data.
4. Mark the run `quarantined` and prevent its outputs from entering a release
   or paper table until reviewed.
5. Determine whether the event is research-only or could have affected an
   external system. Escalate immediately if the latter is uncertain.
6. Write a short hypothesis with confidence and list what evidence is still
   missing. Do not state a root cause before evidence supports it.

## 4. Playbooks

### Stale data

Check the data timestamp, exchange/venue calendar, timezone conversion, feed
health, and the last successful manifest. Recompute the age using the same
clock and timezone convention. Do not forward-fill a missing market observation
without recording the rule and its impact. The run is invalid for claims that
depend on timely data if the allowed age was exceeded and no preregistered
handling rule exists.

### Gross-exposure limit

Recompute notional from the position and price snapshots, verify the capital
denominator and units, then inspect whether the breach is a real exposure or a
stale/duplicated event. Do not change the limit after observing the result.
If a correction is justified, create a new protocol version and rerun; do not
retroactively relabel the original result.

### Drawdown limit

Verify the equity-curve peak, valuation timestamp, fees, cash, and missing
marks. The drawdown formula is (D_t=1-V_t/M_t), where
(M_t=\max_{u\le t}V_u). If the input series or currency conversion is wrong,
quarantine all dependent metrics and rebuild from the earliest affected point.

### Reconciliation failure

Compare orders, fills, fees, positions, and cash by stable event identifiers.
Check duplicate IDs, unknown order IDs, overfills, side mismatches, and missing
fills. An unfilled order is not automatically an error; it is a valid outcome
that must be recorded. An unexplained fill, overfill, or cash mismatch blocks
the run from publication and promotion.

### Reproduction mismatch

Recompute the configuration and run identifiers first. Then compare dependency
versions, input manifests, seeds, numerical tolerances, and hardware-sensitive
operations. Keep both outputs and create a discrepancy report. A mismatch is a
finding, not permission to edit the expected output until it matches.

## 5. Closure record

```yaml
incident_id: INC-YYYY-NNN
run_id: <run identifier>
severity: S0|S1|S2|S3
detected_at: <UTC timestamp>
closed_at: <UTC timestamp or null>
impact: <affected artifacts or external systems>
root_cause: <evidence-backed statement or unknown>
containment: <actions taken>
correction: <new commit/run/protocol, if any>
validation: <tests, reconciliation, or reproduction evidence>
publication_decision: released|blocked|withdrawn|research_only
follow_up: []
```

Closure requires a reviewer to verify the evidence and confirm that the
original artifact was preserved. Unknown root cause is an acceptable closure
state only when the affected outputs remain blocked and follow-up ownership is
recorded.

## 6. External dependencies and blockers

The repository has pure checks and an event-ledger implementation, but no
pager, run quarantine service, durable incident database, secrets manager,
broker kill switch, or on-call rotation. Those controls must be integrated and
tested before any production claim. NIST's guidance explicitly includes
incident response, recovery, communication, and change management in lifecycle
risk treatment; this document provides the local procedure but not those
external capabilities.
