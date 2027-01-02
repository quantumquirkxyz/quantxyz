# `main` branch protection policy

Status: proposed; no GitHub administrative setting is changed by this
document.

## Verified repository state

The post-audit inspection of `quantumquirkxyz/quantxyz` found:

- `main` exists and its audited head is `5ff965765c22a616713b7f620c416b877eacb511`.
- branch protection is disabled;
- required status-check enforcement is disabled;
- no repository rulesets are configured;
- the `quality` and `reproducibility` workflows pass on the audited head.

This is an evidence record, not an authorization to change repository
administration.

## Proposed protection contract

The repository should require the following before a pull request can merge
into `main`:

| Control | Proposed setting | Reason |
| --- | --- | --- |
| Direct pushes | Disabled for normal contributors | Preserve review and provenance |
| Pull request | Required | Make changes auditable |
| Approval | At least one approving review | Independent review of research and code |
| Stale approval | Dismiss when new code changes the reviewed diff | Prevent approval drift |
| Conversation resolution | Required | Close review findings before merge |
| Required checks | `quality / python-quality`; `reproducibility / reproducibility` | Enforce the existing gates |
| Branch freshness | Require the branch to be up to date before merge | Test the merge result |
| Force-push/deletion | Prohibited | Preserve history and the permanent branch |
| Administrator bypass | Restricted to repository owners and documented | Emergency path remains auditable |

The benchmark workflow is intentionally not a required merge check until a
stable runner, baseline policy, and noise tolerance have been reviewed.

## Verification procedure after an authorized change

An authorized administrator should verify the configuration with the GitHub
branch-protection and ruleset APIs, then open a disposable test pull request:

1. confirm the two required checks are reported with their exact names;
2. confirm a pull request without approval cannot merge;
3. confirm a failing quality or reproducibility check blocks merge;
4. push a new commit after approval and confirm stale approval behavior;
5. confirm unresolved conversations block merge;
6. confirm direct pushes, force pushes, and branch deletion are rejected;
7. record the resulting configuration and test PR URL in the governance log.

No production code, research result, or live trading action is implied by this
policy. It governs repository change control only.
