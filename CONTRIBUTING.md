# Contributing to quantxyz

## Scope

Contributions should improve the learning path, research validity, reusable implementation, or reproducibility of the repository.

## Before coding

Open or update a work item that states:

- the objective and affected roadmap phase;
- the research or engineering rationale;
- expected files and validation;
- data, licensing, and security constraints.

## Atomic changes

Create one commit per independent logical change or newly created file. Do not split a single line of reasoning into meaningless fragments. Use imperative English commit messages in the form:

    type(scope): summary

Examples include:

    feat(pricing): implement analytical call pricing
    test(pricing): add put-call parity invariant
    docs(data): define point-in-time data contract

Issue titles use `[Area] Concrete verifiable goal`. Pull request titles use
`<type>(<scope>): <imperative summary>` and the body includes
`Closes #<issue-number>`.

## Research changes

Research code must identify:

- hypothesis or learning objective;
- data provenance and timestamp semantics;
- assumptions and units;
- costs and capacity when a strategy is evaluated;
- validation and failure modes.

## Pull requests

A pull request should explain what changed, how it was validated, and what remains uncertain. It must not contain credentials, private datasets, generated binaries, or unsupported claims of profitability.

## Permanent branch workflow

The repository uses a dual-branch workflow. `main` is the stable merged
baseline. `feat/quant-research-foundation` is the permanent integration branch
for quantitative-finance curriculum and research changes; it must never be
deleted after a merge.

Every change cycle follows this sequence:

1. Open a GitHub Issue with scope, acceptance criteria, data constraints, and
   validation requirements.
2. Synchronize `feat/quant-research-foundation` with `main`.
3. Implement and validate the work on `feat/quant-research-foundation`.
4. Open a PR from `feat/quant-research-foundation` to `main` and include
   `Closes #<issue-number>` in its body.
5. Resolve CI and review findings on the working branch.
6. Merge with the standard merge method and keep the head branch.

Repository administrators should confirm that GitHub's automatic head-branch
deletion setting is disabled. If it is enabled, the branch must be restored
immediately after a merge and the setting must be documented in the issue.
