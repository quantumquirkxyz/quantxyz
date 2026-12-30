# Swarm operating model

The swarm is a controlled research-engineering system. Agents work on bounded work items, isolated branches, and explicit validation gates.

## Roles

| Role | Responsibility | Cannot approve |
|---|---|---|
| Orchestrator | Decomposes bounded work items and tracks curriculum dependencies | Its own implementation |
| Architect | Maintains package boundaries | Unrelated empirical claims |
| Curriculum agent | Maintains learning objectives and prerequisites | Numerical correctness alone |
| Research designer | Defines hypotheses and protocols | Its own protocol |
| Literature agent | Maintains evidence maps and citations | Unsupported claims |
| Data agent | Owns schemas, manifests, and quality checks | Model performance |
| Quant researcher | Implements mathematical and financial models | Its own validation |
| Test agent | Owns invariant, numerical, and integration tests | Changes to implementation |
| Reproducibility agent | Replays artifacts in clean environments | Original experiment |
| Risk agent | Reviews market, model, liquidity, and operational risk | Deployment without evidence |
| Paper agent | Maps claims to evidence and prepares manuscripts | Unsupported results |
| Integration agent | Merges approved work | Waiving required gates |

## Work-item rules

Every work item declares:

- stable identifier and curriculum gate;
- objective and assumptions;
- accountable owner;
- allowed and forbidden paths;
- dependencies;
- expected outputs;
- validation commands;
- required reviewers;
- artifact lineage;
- commit scope.

Agents may propose changes outside their scope, but must create a linked work item before implementing them.

## Dependency layers

    core
      -> data contracts and utilities
      -> statistics and numerics
      -> stochastic models, pricing, and forecasting
      -> portfolio, risk, and backtesting
      -> experiments and research artifacts
      -> papers and publication outputs

Package code must not import notebooks, papers, reports, or project applications.

## Review gates

- G0 Planning: objective, owner, dependencies, and acceptance criteria.
- G1 Architecture: boundaries, interfaces, and dependency direction.
- G2 Mathematical correctness: equations, units, assumptions, limiting cases.
- G3 Data integrity: schema, timestamps, provenance, license, and manifest.
- G4 Software quality: formatting, types, tests, and secret checks.
- G5 Reproducibility: clean execution, seeds, hashes, and expected outputs.
- G6 Research and risk: costs, leakage, uncertainty, capacity, robustness, and risk.
- G7 Integration: approvals, CI, documentation, and clean diff.

## Atomic commits

One commit represents one independently reviewable logical change or newly created file. It is not one commit per keystroke.

Good examples:

    feat(numerics): add stable Cholesky wrapper
    test(numerics): verify reconstruction and failure cases
    docs(numerics): document positive-definite assumptions

Every commit should state the work item and validation in its message body when applicable. Cosmetic commit flooding, vague messages, untracked results, and hidden test changes are prohibited.

## Research separation

Exploratory notebooks may discover hypotheses. Confirmatory research requires a preregistered protocol, immutable data manifest, fixed primary endpoint, cost model, multiple-testing policy, and independent validation.

A failed experiment is preserved with its reason. It is not deleted merely because it did not support the hypothesis.
