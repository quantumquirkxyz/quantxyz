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
