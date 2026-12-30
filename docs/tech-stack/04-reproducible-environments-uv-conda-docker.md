# Reproducible Quant Environments

Reproducibility has three layers: dependency resolution, operating-system
runtime, and numerical execution. A lockfile constrains package versions;
Docker constrains the runtime image; explicit seeds constrain stochastic
experiments. None of these alone guarantees bitwise equality across CPUs.

| Layer | Practice | Verification |
|---|---|---|
| Python packages | lock with uv or conda | install from a clean cache |
| Native libraries | pin image and BLAS family | record NumPy configuration |
| Data | immutable versioned partitions | hash schema and files |
| Randomness | seed every generator | replay a fixed fixture |
| Delivery | Docker plus CI | build and test from scratch |

Use `pyproject.toml` as the source of project metadata, keep the lockfile under
version control, and avoid mixing ad-hoc system packages into a research run.
Container images should be small, non-root, and identified by a digest in
production. A research result is not reproducible if its data snapshot,
environment, code revision, and configuration hash are missing.
