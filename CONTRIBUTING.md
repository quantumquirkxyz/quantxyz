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

## Research changes

Research code must identify:

- hypothesis or learning objective;
- data provenance and timestamp semantics;
- assumptions and units;
- costs and capacity when a strategy is evaluated;
- validation and failure modes.

## Pull requests

A pull request should explain what changed, how it was validated, and what remains uncertain. It must not contain credentials, private datasets, generated binaries, or unsupported claims of profitability.
