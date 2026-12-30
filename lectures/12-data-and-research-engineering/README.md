# Domain 12 — Data and Research Engineering

This track turns a computational investigation into a citable, reviewable, reproducible research artifact.

## Learning sequence

1. **Research specification** — write a question, estimand, hypothesis, protocol, and falsification rule before analysis.
2. **Provenance** — record source revision, data manifest, configuration, environment, seeds, and transformations.
3. **Reproducible execution** — make a clean environment reproduce the same outputs without hidden state.
4. **Monitoring and model risk** — define drift, data-quality alerts, limits, incident response, and rollback.
5. **Model cards and limitations** — document intended use, non-use, assumptions, evaluation, failure modes, and ethical concerns.
6. **Publication** — connect figures and tables to code, cite software/data, preserve artifacts, and distinguish evidence from speculation.

## Artifacts

- [Research protocols and estimands](notes/01-protocols-estimands-and-falsification.md)
- [Reproducibility and provenance](notes/02-reproducibility-and-provenance.md)
- [Model cards and publication](notes/03-model-cards-and-publication.md)
- [Curriculum map](curriculum-map.yaml)
- [Worked problem](worked-problems/01-reproducible-research-record.md)
- [References](references.md)
- [Practical notebook](notebooks/reproducibility-and-publication.ipynb)
- [Assets policy](assets/README.md)

The notebook demonstrates deterministic hashes, a manifest-like record, a monitoring calculation, and a publication traceability table. It does not claim that a synthetic experiment is market evidence.

## Ordered sub-track map

GitHub displays directory names lexicographically. Use this numerical order for study:

- [12.1 — point in time and survivorship](12.1-point-in-time-and-survivorship/)
- [12.2 — manifests hashes and partitioned storage](12.2-manifests-hashes-and-partitioned-storage/)
- [12.3 — preregistration and falsification](12.3-preregistration-and-falsification/)
- [12.4 — typed python and property testing](12.4-typed-python-and-property-testing/)
- [12.5 — deterministic replay](12.5-deterministic-replay/)
- [12.6 — model cards and latex publication](12.6-model-cards-and-latex-publication/)
