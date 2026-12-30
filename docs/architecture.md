# Repository architecture

    curriculum -> notebooks -> src/quantxyz -> tests
                    |             |
                    v             v
                projects ------> papers
                    ^
                    |
              data contracts

## Separation of concerns

- Curriculum explains dependencies and competence.
- Notebooks expose reasoning and experiments.
- Source code contains tested reusable logic.
- Projects define bounded research systems.
- Papers communicate claims with evidence and limitations.
- Data contracts preserve provenance without committing datasets.

The repository is intentionally Python-first for numerical research, but project boundaries should remain language-neutral where execution or exchange integration requires it.
