# Phase 8 education: reproducibility, monitoring, and publication

Phase 8 turns a quantitative-finance experiment into an auditable research
artifact. It does not turn a backtest into evidence of a live trading edge.
The phase connects four layers:

1. **Identity** — the source revision, configuration, data manifest, seed, and
   environment are recorded together.
2. **Observation** — deterministic checks expose stale data, excess exposure,
   drawdown breaches, and reconciliation failures.
3. **Governance** — model cards, approvals, decision logs, and incident records
   state what the system is allowed to do and what remains unknown.
4. **Communication** — a paper or report is generated from frozen artifacts,
   with limitations and reproduction instructions.

## Learning path

| Unit | Question | Repository anchor | Competence check |
| --- | --- | --- | --- |
| Reproducibility | What exactly identifies a run? | `reproducibility.md` and `src/quantxyz/core/reproducibility.py` | Recompute a run identifier and explain which input changed when it changes. |
| Monitoring | Which observable states require attention? | `monitoring-and-model-risk.md` and `src/quantxyz/core/monitoring.py` | Construct a snapshot and classify every returned alert without taking an automated action. |
| Provenance | Can another researcher trace an artifact to its inputs? | `publication-and-provenance.md` | Produce a manifest linking code, configuration, data, environment, and output. |
| Incidents | What happens when a research or paper-trading control fails? | `incident-runbook.md` | Triage a stale-data and reconciliation incident while preserving evidence. |
| Protocol | What is fixed before evaluation? | `research/protocols/phase-08.md` | Write a preregistration with endpoints, stopping rules, dependencies, and falsification criteria. |

## Phase 8 boundary

The current package provides local, deterministic Python helpers and tests. It
does not provide a production scheduler, secret management, data vendor, live
broker connection, model registry, incident paging service, or cryptographic
artifact-attestation deployment. Those are named as external dependencies in
the protocol and workflow documents instead of being implied by this package.

## Evidence standard

Every claim in a Phase 8 report must be classified as one of:

- **Observed** — directly produced by a recorded run.
- **Derived** — calculated from observed values using a stated formula.
- **Assumed** — selected for the experiment and subject to sensitivity checks.
- **Unavailable** — dependent on a system or dataset not present in this repository.

An unavailable production control must never be described as implemented merely
because a checklist or interface exists.
