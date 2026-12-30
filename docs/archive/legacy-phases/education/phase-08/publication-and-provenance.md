# Artifact provenance and publication workflow

## 1. Artifact graph

Treat a paper as a view over an artifact graph rather than as an isolated
document:

```mermaid
flowchart TD
    C[Code commit] --> R[Run manifest]
    K[Configuration] --> R
    D[Immutable data manifest] --> R
    E[Environment record] --> R
    R --> O[Metrics and figures]
    O --> P[Paper or report]
    P --> A[Review and release record]
```

Every edge must be inspectable. A figure copied into a paper without its run
manifest is an orphaned artifact and should not be used as primary evidence.

## 2. Minimum manifest

Use a manifest such as:

```yaml
schema_version: "1"
artifact_id: <stable artifact identifier>
artifact_type: experiment|dataset|figure|table|paper
created_at: <UTC timestamp>
source:
  repository: quantumquirkxyz/quantxyz
  git_commit: <full SHA>
  path: <relative path or command>
inputs:
  configuration_hash: <SHA-256>
  data_manifest: <immutable identifier and digest>
  run_id: <run identifier>
  environment_snapshot: <path>
integrity:
  algorithm: SHA-256
  digest: <digest of the canonical artifact>
review:
  status: draft|reproduced|reviewed|released|withdrawn
  limitations: []
```

The manifest must identify the exact input, not merely a vendor name or URL.
For data that cannot be redistributed, record access conditions, a legal
provenance reference, schema/version metadata, and a reproducible extraction
procedure without copying restricted data into the repository.

## 3. Publication gates

Before release, the author records:

1. the preregistered question and primary endpoint;
2. the final code commit and dependency environment;
3. the data manifest and point-in-time policy;
4. all seeds and configuration hashes;
5. the exact command used to produce tables and figures;
6. reproduction status and any numerical discrepancy;
7. sensitivity analyses and negative results;
8. limitations, unavailable dependencies, and prohibited interpretation;
9. an independent review or an explicit statement that it is absent;
10. a release decision with author, date, and evidence links.

Publication is not a promotion-to-live-trading gate. A paper can be released
as research while live execution remains prohibited.

## 4. Provenance technologies

The repository currently uses Git commits, YAML/Markdown manifests, and local
hash functions. A hosted release may additionally use signed build provenance.
GitHub artifact attestations link an artifact to its workflow, repository,
commit, and triggering event, but GitHub explicitly notes that an attestation
is not a guarantee that the artifact is secure; consumers still need a policy
and verification step. See [GitHub artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations).

For research data, the FAIR principles are a useful interoperability target:
findable, accessible, interoperable, and reusable. FAIR does not mean that all
data must be public; access restrictions and licensing still apply. See
[The FAIR Guiding Principles](https://www.nature.com/articles/sdata201618).

## 5. External dependencies and blockers

Not yet supplied by this repository:

- a canonical data registry with immutable object storage;
- a dependency lock generated and enforced in CI;
- signed release artifacts or verified GitHub attestations;
- a DOI/archive workflow for research outputs;
- an independent reviewer assignment and approval store;
- a publication venue's final formatting and data-availability requirements.

Until those dependencies are installed and tested, release records must state
`research_only` and must not claim independently archived or cryptographically
attested provenance.
