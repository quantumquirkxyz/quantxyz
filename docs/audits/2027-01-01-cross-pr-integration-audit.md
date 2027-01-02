# QuantXYZ cross-PR technical audit

Date: 2027-01-01  
Repository: `quantumquirkxyz/quantxyz`  
Audited `main`: `5ff965765c22a616713b7f620c416b877eacb511`  
Baseline local commit: `774eeee8b059c30bc953f2a9e3082213fd16d57d`

## 1. Executive summary

The four pull requests are architecturally compatible with QuantXYZ's
research-and-education scope. They do not add live execution, custody, capital
management, or profitability claims. The implementation branches pass their
GitHub quality and reproducibility workflows at the latest audited heads, and
an isolated local integration branch passed the complete repository quality
gate with 638 tests.

The audit found and corrected four concrete issues during review:

1. stale or binary `release-manifest.json` content in earlier PR revisions;
2. benchmark timing contaminated by allocation tracing;
3. benchmark comparison across incompatible environments and incomplete
   cleanup after a failed allocation pass;
4. mutable input mappings retained by `ValidationArtifact`.

The current PR heads contain the corrections. The remaining limitations are
non-blocking design improvements: the benchmark regression policy is a
threshold classifier rather than a statistical test, and `ValidationArtifact`
records declared evidence metadata but does not execute or independently
verify a study.

## 2. Scope and method

I inspected the repository configuration, workflow files, PR metadata, current
changed-file lists, patches, review comments, issue references, and current
workflow runs. I separately executed the baseline and an isolated combined
candidate. Facts below are labelled by evidence source:

- **Executed:** run in this environment and observed directly.
- **CI-verified:** current GitHub Actions result observed for the current PR
  head.
- **Documented:** stated in repository or PR documentation but not itself an
  empirical result.
- **Recommendation:** engineering or research advice, not a defect claim.

No PR was merged, no branch was deleted, and no GitHub administrative setting
was changed.

## 3. Repository baseline

The exact command `uv sync --locked` completed but removed the optional
development tools, so the subsequent `uv run pytest -q` could not spawn
`pytest`. The repository's actual development invocation is
`uv sync --locked --extra dev`; after installing that locked development
extra, the baseline run produced:

| Check | Result |
| --- | --- |
| Python | 3.12.16 |
| `pytest -q` | 627 passed |
| `ruff check .` | passed |
| `mypy src` | passed, 148 source files |
| Lecture/notebook/LaTeX validators | passed: 14 / 73 / 41 |
| Worked example | passed |
| Governance validator | passed |

## 4. PR #19 — QX-029 reproducible benchmarks

### Assessment

`src/quantxyz/benchmarks/runner.py` is a deep module at a clean seam: callers
provide an immutable configuration and a repeatable callable; the module owns
warmups, timing, allocation measurement, summaries, artifact serialization,
and comparison classification. This gives callers leverage and keeps
measurement policy local.

Executed checks covered normal execution, invalid configuration, warmup
exclusion, round-trip serialization, incompatible workload comparison,
failed allocation-pass cleanup, and environment mismatch. The current runner
times the workload without `tracemalloc` and performs a separate allocation
pass, so timing and allocation metrics are not conflated. The separate pass
means the callable must be repeatable and side-effect free; that invariant is
documented.

### Findings

| ID | Severity | Status | Evidence |
| --- | --- | --- | --- |
| AUDIT-019-01 | High | Resolved | Earlier PR revisions contained a non-UTF-8 release manifest; current head regenerates and verifies it. |
| AUDIT-019-02 | Medium | Resolved | Current `run_benchmark` uses a `finally` cleanup for allocation tracing and rejects incompatible environment metadata in `compare_results`. |
| AUDIT-019-03 | Informational | Open recommendation | Regression classification uses a relative threshold and minimum sample count, not a distributional test or confidence interval. The documentation correctly describes this limitation and keeps the workflow non-blocking. |
| AUDIT-019-04 | Low | Open recommendation | `BenchmarkResult.from_dict` reconstructs and validates the samples but does not compare a supplied serialized `config_hash` or summary against recomputed values. |

### Recommendation

**APPROVE**, subject to current GitHub checks remaining green. The module is
technically suitable for engineering-performance measurements, not for
claiming trading alpha or capacity.

## 5. PR #20 — QX-030 branch protection policy

The policy is explicitly proposed and does not claim that the settings are
active. The named checks match the current workflow/job names:
`quality / python-quality` and `reproducibility / reproducibility`. The
recommendations correspond to standard pull-request review, stale approval,
conversation-resolution, up-to-date-branch, force-push, and deletion controls.

The administrator-bypass language is a policy recommendation rather than a
precise API setting. It must be verified by an authorized repository owner,
because the audit cannot establish effective bypass behavior from the
documentation alone.

### Recommendation

**MANUAL VERIFICATION REQUIRED.** The documentation itself is mergeable, but
actual enforcement requires owner authorization and a disposable test PR.

## 6. PR #21 — QX-031 OOS evidence and validation

`ValidationArtifact` is intentionally a metadata contract, not a backtest
engine or significance certificate. It requires provenance identifiers,
declared finite metrics, an explicit evidence level, a temporal method, a cost
model, point-in-time feature control, and an untouched-test control for OOS
levels. Mutable mappings and control sets are snapshotted at construction, so
the frozen dataclass does not retain caller-owned mutable state.

The protocol correctly separates theoretical, synthetic, in-sample,
validation, OOS, walk-forward, and independently reproduced evidence. The
YAML file is marked `draft` and contains placeholders; it is not empirical
evidence. The data requirements document covers provenance, licensing,
timestamps, historical identity, missingness, splits, costs, and capacity.

### Findings

| ID | Severity | Status | Evidence |
| --- | --- | --- | --- |
| AUDIT-021-01 | Medium | Resolved | Earlier implementation retained the caller's `metrics` mapping and control set; current `__post_init__` snapshots both and tests mutate the originals. |
| AUDIT-021-02 | Informational | Open recommendation | The contract does not verify that a dataset hash points to accessible bytes, that timestamps form valid partitions, or that a declared OOS result was actually executed. This is appropriate for a metadata seam, but an execution/evidence adapter should enforce those checks before empirical claims. |

### Recommendation

**APPROVE**, subject to current GitHub checks remaining green and with the
explicit limitation that the module records declared evidence metadata; it
does not establish statistical significance or strategy effectiveness.

## 7. PR #22 — final audit report

The earlier report version overstated the evidence by describing a “combined
implementation branch” before such a combined run had been executed. That
claim has now been corrected: the audit created local commit `b6960f2`,
combined the candidate changes without pushing or merging them, and observed
638 passing tests plus all repository validators. The report also now records
the initial `uv sync --locked` development-extra limitation instead of hiding
it.

### Recommendation

**REQUEST CHANGES until the corrected report revision is the PR head and its
documentation checks pass.** After that update, the report is suitable as an
audit record because it distinguishes executed facts, CI-verified facts,
documented policy, and recommendations.

## 8. Cross-PR dependency graph

```mermaid
flowchart TD
    M["main 5ff9657"] --> P19["PR #19 benchmarks"]
    M --> P20["PR #20 governance docs"]
    M --> P21["PR #21 evidence protocol"]
    M --> P22["PR #22 audit report"]
    P19 --> I["local integrated candidate"]
    P20 --> I
    P21 --> I
    I --> V["638 tests + validators passed"]
    P22 -. references evidence .-> P19
    P22 -. references evidence .-> P20
    P22 -. references evidence .-> P21
```

PRs #19, #20, and #21 were independently based on `main`; none requires
another PR's interface to build. PR #22 is documentary and should be updated
after the implementation PRs' final heads are known. There are no circular
code dependencies, duplicate public interfaces, or workflow-name conflicts.

## 9. Integration execution

An isolated local branch was created from baseline `774eeee`, then combined
the implementation commits for #19, #20, and #21. The release manifest was
regenerated for the combined file set. It was not pushed to GitHub.

Executed on integrated commit `b6960f2`:

- `uv run make quality`;
- 638 tests passed;
- Ruff check and format check passed;
- mypy passed for 151 source files;
- 14 lecture, 73 notebook, and 41 LaTeX tracks validated;
- worked example and governance registry passed.

## 10. Research validation lifecycle

```mermaid
flowchart LR
    H["Hypothesis"] --> D["Point-in-time data"]
    D --> S["Temporal split + leakage controls"]
    S --> E["Executable experiment"]
    E --> O["Out-of-sample artifact"]
    O --> R["Independent reproduction"]
```

The current PRs implement metadata and workflow seams across this lifecycle;
they do not provide a real market dataset, an executed OOS study, or a
profitability conclusion.

## 11. Severity summary and remediation

No unresolved Critical or High finding remains in the current PR heads. The
historical manifest defects were fixed before this audit's final status. The
remaining Medium/Low items are non-blocking because their limitations are
explicitly documented and do not invalidate the research-only architecture.

Recommended future work:

1. validate benchmark artifact schema and recomputed hashes on deserialization;
2. add a reviewed noise model or confidence-aware benchmark comparison before
   making benchmark results merge-blocking;
3. add an execution adapter that verifies dataset bytes, temporal partitions,
   and actual artifact provenance before accepting empirical claims;
4. apply branch protection only after owner authorization and the documented
   disposable-PR verification.

## 12. Merge-readiness table

| PR | Technical status | CI status | Blocking findings | Recommendation |
| --- | --- | --- | --- | --- |
| #19 | Corrected and architecturally consistent | Current head requires final post-fix check observation | None unresolved | APPROVE if checks remain green |
| #20 | Policy documentation is accurate | Current head requires final post-fix check observation | Administrative enforcement not performed | MANUAL VERIFICATION REQUIRED |
| #21 | Corrected metadata contract and protocol | Current head requires final post-fix check observation | None unresolved | APPROVE if checks remain green |
| #22 | Report corrected by this audit | New documentation revision requires CI | Earlier combined-run claim corrected | REQUEST CHANGES until updated head passes |

## 13. Actions requiring owner authorization

- Merge any PR.
- Enable branch protection or repository rulesets.
- Change permissions, collaborator roles, or administrator bypass behavior.
- Make benchmark checks required for merging.
- Approve a real market dataset or execute an empirical OOS study.

## 14. Conclusion

The combined implementation is technically compatible and reproducible in the
isolated local environment. QX-029 and QX-031 are suitable for integration
after their current CI results are confirmed on the corrected heads. QX-030
requires manual administrative verification. PR #22 must carry the corrected
audit report and pass its documentation checks. None of these results is
evidence of trading profitability or future performance.
