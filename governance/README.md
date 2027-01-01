# Research governance

The repository distinguishes educational exploration from confirmatory research and production candidates.

Every research claim should be traceable to a question, protocol, data manifest, code commit, experiment output, risk review, and paper or report. Negative and failed results remain valuable artifacts when their causes are documented.

## Status dimensions

Software implementation status is recorded separately from research evidence:

- `implemented` means the code path exists and its unit/integration checks pass;
- `validated_slice` means a bounded slice has evidence, but an external or
  domain-specific blocker remains;
- `validated` means the declared software and research validation scope is
  complete for the item;
- `promoted` means the curriculum gate is approved for its stated scope;
- `independent_reproduction` is a gate requirement, not a synonym for tests.

The governance registries must agree on the gate and evidence status. Passing
software tests must not promote a result whose blockers include licensed data or
independent reproduction.

The validator also rejects duplicate identifiers, unknown gates, missing
evidence paths, invalid lifecycle states, missing evidence records, and promoted
gates that still declare blockers.

The aggregate `C0-C8` integration work item is an explicit exceptional
reference: it tracks cross-gate review and is validated independently from any
single curriculum gate.

## Required gates

- preregister the primary endpoint before inspecting final test performance;
- freeze data and point-in-time rules;
- include realistic costs and capacity;
- report uncertainty and multiple-testing exposure;
- require independent reproducibility review before publication;
- require explicit risk review before any paper-trading or live integration.

The commit history is an audit trail. Atomic commits improve rollback and reviewability; artificial commit inflation is prohibited.
