# Phase 8 protocol — reproducibility, monitoring, and publication

**Protocol status:** template for preregistration  
**Scope:** research and paper-trading artifacts only  
**Live execution:** prohibited by this protocol

## 1. Research question

Can an experiment in `quantxyz` be independently reconstructed from a source
revision, canonical configuration, immutable data manifest, seed, and captured
environment, while its observable monitoring and publication status remain
auditable?

This is a systems and governance question. It does not claim that a model is
predictive, profitable, suitable for live execution, or safe merely because it
has a reproducible run.

## 2. Preregistered objects

Before executing the final evaluation, create:

```yaml
protocol_id: EXP-YYYY-NNN-phase-08
protocol_version: 1
question: <one-sentence question>
git_commit: <full source SHA>
configuration: <path>
configuration_hash: <full SHA-256>
data_manifest: <immutable identifier and digest>
seed: <integer or explicitly deterministic>
environment: <captured environment path>
primary_endpoint: <one endpoint and unit>
secondary_endpoints: []
comparison_tolerance: <absolute/relative rule>
monitoring_limits:
  max_data_age_seconds: <non-negative number>
  max_gross_exposure: <non-negative fraction>
  max_drawdown: <non-negative fraction>
stopping_rules: []
falsification_criteria: []
publication_status: research_only
```

The configuration hash must be recomputed from the canonical configuration;
it must not be manually copied from an earlier run. If the protocol changes
after data inspection, increment `protocol_version`, record the reason in the
decision log, and do not treat the changed protocol as the original test.

## 3. Primary endpoint and calculations

The protocol must select one primary endpoint before evaluation. For example,
for a numerical reproduction task, let (y_i) be the reference output and
\hat y_i the reproduced output for (n) aligned observations. Define

$$
  \operatorname{MAE}=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|,
  \qquad
  \operatorname{RMSE}=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}.
$$

The protocol must state which one is primary, the units, alignment rule, and
the acceptance tolerance ε. A result passes that endpoint only if the declared
rule holds, for example `MAE <= ε`; this is an acceptance criterion, not an
estimate of generalization or trading performance.

For a monitoring study, the primary endpoint may instead be the rate of
correctly classified synthetic alert cases. The cases, labels, and expected
codes must be frozen before execution. Do not report a number until the test
fixture and calculation command are recorded.

## 4. Required evidence

The final artifact bundle contains:

1. protocol and decision-log entry;
2. source commit and diff summary;
3. configuration and full configuration hash;
4. immutable data manifest or a precise explanation of unavailable data;
5. seed and environment snapshot;
6. raw outputs, derived metrics, and figure/table source files;
7. test output and reproduction attempt;
8. monitoring snapshots and incident records, if any;
9. model card or explicit statement that no model is evaluated;
10. limitations and publication decision.

## 5. Publication workflow

The workflow is:

```mermaid
flowchart LR
    P[Preregister] --> X[Execute frozen run]
    X --> V[Verify lineage and tests]
    V --> R[Independent reproduction]
    R --> D[Decision log]
    D --> U[Research release or block]
```

`Research release` means the artifact is suitable for educational or scholarly
inspection under its stated limitations. It does not mean model approval,
investment advice, or authorization for live execution.

## 6. Falsification and stop rules

The protocol must block publication as a successful reproduction when any of
the following is true:

- the configuration hash cannot be recomputed;
- the source revision is unknown or differs without a versioned explanation;
- the data manifest is mutable, missing, or not legally accessible;
- required outputs cannot be regenerated within the declared tolerance;
- an unexplained ledger reconciliation failure exists;
- an incident changes the primary endpoint after inspection;
- a required external dependency is absent and the report presents it as present.

These rules do not prove that a passing result is correct. They define the
minimum evidence needed to call the artifact a reproducible Phase 8 result.

## 7. External dependencies and blockers

The local repository currently provides the hashing/run-ID helpers, environment
snapshot, pure monitoring checks, model-card directory, protocol directory,
tests, and event-ledger logic. The following are not supplied and remain
explicit blockers for a production-grade release:

- immutable data storage and a validated data registry;
- a dependency lock and hermetic/containerized execution;
- an independent reproduction service or reviewer;
- durable monitoring ingestion, alert routing, and incident storage;
- model approval, rollback, and decommissioning controls;
- verified signed artifact attestations and an archival/DOI workflow;
- any exchange, broker, custody, or live-market integration.

Until each dependency is implemented and tested, all Phase 8 outputs must be
labelled `research_only` and any unavailable evidence must be stated in the
paper or report.

## 8. References

- Mitchell et al., *Model Cards for Model Reporting*:
  <https://research.google/pubs/model-cards-for-model-reporting/>.
- Wilkinson et al., *The FAIR Guiding Principles for scientific data management
  and stewardship*: <https://www.nature.com/articles/sdata201618>.
- NIST, *AI RMF Core* (post-deployment monitoring, incident response, recovery,
  and change management): <https://airc.nist.gov/airmf-resources/airmf/5-sec-core/>.
- GitHub Docs, *Artifact attestations*:
  <https://docs.github.com/en/actions/concepts/security/artifact-attestations>.
