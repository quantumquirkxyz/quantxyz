# Post-merge remediation audit

## Revalidated baseline

The working checkout was inspected on `feat/quant-research-foundation` at
`0201cf1`. It is clean and contains seven commits not present in
`origin/main`; no local evidence establishes that those commits have been
merged to `main`.

## Confirmed findings addressed in this increment

| Finding | Root cause | Resolution |
|---|---|---|
| QX-004 | Mapping keys were coerced to strings during canonicalisation. | Canonical mappings now use sorted typed key/value pairs and reject composite keys. |
| QX-005 | Equal-precedence records compared only value. | Full observation metadata is compared and conflicts are rejected deterministically. |
| QX-006 | Some public portfolio interfaces lacked finite/symmetry checks. | Risk metrics and covariance intensity now validate finite domains explicitly. |
| QX-012 | Integrated risk report used signed drawdown and could report negative tail loss. | Integrated report now uses the repository convention: non-negative loss, ES, and drawdown. |
| QX-013 | Frozen evidence still exposed mutable arrays and mappings. | Evidence owns defensive copies and exposes read-only nested state. |
| Additional fill identity | Fill IDs used only order ID and timestamp. | Event sequence is included, with deterministic ordering for same-timestamp events. |
| Governance status drift | Work items overstated validation relative to gates. | Work-item statuses now reflect `promoted` or `validated_slice`; a validator enforces agreement. |

## Deferred or permission-bound work

Branch protection, GitHub Issues/PR creation, independent approvals, and remote
CI configuration require repository permissions and live GitHub state. They are
not claimed as completed by this local implementation. Benchmarking and deeper
research validation remain separate tasks because they require representative
workloads and empirical data, not only unit tests.

## PR #9 integration addendum

PR #9 was opened on `remediation/wave1-integrity`, merged as commit
`a7190b19a3f131bf5799ac4c672fcace69488357`, and closed Issue #8. Local evidence
for that increment was 619 passing tests, Ruff, mypy, governance, lecture,
LaTeX, worked-example, and release-manifest checks. The remote branch inspection
confirmed that `main` was unprotected at the time of integration. This addendum
does not promote research evidence beyond the statuses recorded in the
governance registries.

See [`remediation-roadmap.md`](remediation-roadmap.md) for the current QX-016
through QX-026 status and explicit blockers.
