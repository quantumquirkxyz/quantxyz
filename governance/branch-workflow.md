# Permanent branch workflow

## Branch roles

| Branch | Role | Retention |
|---|---|---|
| `main` | Stable merged baseline | Permanent |
| `feat/quant-research-foundation` | Active integration branch for the Quant Finance curriculum and research lab | Permanent; never delete |

## Change cycle

```mermaid
flowchart LR
    I[GitHub Issue] --> S[Sync working branch]
    S --> W[Implement and validate]
    W --> P[Open PR to main]
    P --> C[Fix CI and review findings]
    C --> M[Merge without deleting branch]
    M --> S
```

1. Create an issue that states the research or engineering objective,
   acceptance criteria, affected artifacts, and data/security constraints.
2. Update `feat/quant-research-foundation` from `main` before starting work.
3. Implement the change on the working branch with small, reviewable commits.
4. Run local quality gates and open a PR whose body contains `Closes #<issue>`.
5. Resolve every CI and review finding on the working branch.
6. Merge the PR with a standard merge commit. Never pass a delete-branch flag.
7. Verify that both remote refs still exist after the merge.

## Semantic governance

Issue titles follow `[Area] Concrete verifiable goal`; PR titles follow
`<type>(<scope>): <imperative summary>`. Every PR body includes
`Closes #<issue-number>` and names its validation evidence.

Repository maintainers must check the GitHub repository setting for automatic
head-branch deletion before each merge. The working branch is part of the
repository's operating model, not a disposable feature branch.
