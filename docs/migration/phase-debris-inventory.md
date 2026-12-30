# Phase debris inventory and disposition

The repository previously used `phase-*` names across teaching notes, notebooks,
projects, tests, source experiments, governance gates, and paper directories.
This inventory records what was moved, what remains intentionally immutable, and
where a learner should go now.

## Archived or renamed in this change

| Former location or pattern | Disposition | Traceability |
| --- | --- | --- |
| `docs/education/phase-*` | Moved to `docs/archive/legacy-phases/education/` | [`legacy-phase-map.md`](legacy-phase-map.md) |
| `docs/phases/phase-*` | Moved to `docs/archive/legacy-phases/phases/` | [`legacy-phase-map.md`](legacy-phase-map.md) |
| `docs/phase-02-stochastic-modeling.md` | Moved to `docs/archive/legacy-phases/` | Git rename history and migration map |
| `docs/phase-03-markets-microstructure.md` | Moved to `docs/archive/legacy-phases/` | Git rename history and migration map |
| `tests/test_phase*.py` | Renamed to conceptual test names where the filename was learner-facing | Test references remain in the same test suite |
| Lecture root notes in T04, T06, T07, and T08 | Moved into each track's `notes/` directory | Track `README.md` and `curriculum-map.yaml` |

## Intentionally retained outside this documentation scope

The following paths contain executable or operational artifacts and were not
modified in this pass:

- `src/quantxyz/experiments/phase01.py`
- `projects/phase-01-foundations/`
- `research/model-cards/phase-08-template.md`
- `research/protocols/phase-08.md`
- `governance/swarm-completion-ledger.yaml`
- `papers/latex/phase-*`

They remain valid historical references. Their migration is a separate change
because renaming them can alter import paths, experiment manifests, governance
evidence, or publication provenance.

## New rule

Use conceptual track names for new lecture notes, worked problems, notebooks,
tests, and references. Use a phase identifier only when preserving historical
provenance or an executable compatibility path.
