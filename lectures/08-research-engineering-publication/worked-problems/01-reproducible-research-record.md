# Worked problem: a reproducible research record

## Assumptions

The experiment is deterministic for a fixed code revision, input manifest,
configuration, and random seed. Reproducibility means identical declared
inputs produce the same declared outputs; it does not prove that the model is
correct or that the result generalizes.

Create a record containing the research question, estimand, data-manifest hash,
code revision, configuration, random seed, output paths, and limitations. For a
deterministic summary $y=f(\text{inputs},\text{code},\text{seed})$, a second
run should reproduce the same $y$. If any input or code revision changes,
the record must identify the changed provenance rather than silently
overwriting the prior result.
