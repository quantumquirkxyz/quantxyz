# DevOps and CI/CD for quants

CI is an executable statement of which mathematical and software claims must
remain true after a refactor.

## The dual-branch workflow

~~~mermaid
flowchart LR
    I[Issue: define scope] --> F[feat/quant-research-foundation]
    F --> L[Local lint, types, tests, validators]
    L --> P[Pull request to main]
    P --> C[GitHub Actions and review]
    C --> M[Merge to main]
    M --> F
~~~

The main branch is stable. The permanent feature branch is an integration
workspace and is never deleted. Every meaningful change begins with an issue,
records its rationale in a commit, and exposes reproducible validation commands.

## What the workflows catch

The quality workflow checks out the exact commit, installs development
dependencies, runs make quality, checks Markdown links, builds a release
manifest, and imports the package in a clean replay environment.

1. ruff check catches unused imports, risky syntax, and style defects.
2. mypy src catches incompatible types before numerical experiments.
3. pytest runs unit, integration, invariant, and curriculum tests.
4. Lecture validators catch malformed math, stale paths, repeated padding, and
   missing ordered links.
5. Notebook validation checks executed cells, visual output, seeds, forbidden
   network imports, and quantxyz usage.
6. The LaTeX validator checks depth, escaped percentages, delimiters, and
   generated boilerplate.

The reproducibility workflow builds a manifest from the exact GITHUB_SHA,
verifies its source revision, installs the package in isolation, and runs the
clean reproduction command. A green local test is insufficient if the release
cannot be reconstructed from the commit.

## Reproduce CI locally

~~~bash
python -m pip install -e ".[dev,notebooks]"
make quality
python tools/check_markdown_links.py
python scripts/generate_figures.py --check
python scripts/build_release_manifest.py build --output /tmp/release.json
python scripts/build_release_manifest.py verify --manifest /tmp/release.json
python scripts/reproduce_run.py --manifest /tmp/release.json -- python -m pytest -q
~~~

## Release manifest pipeline

~~~mermaid
sequenceDiagram
    participant Dev as Developer
    participant CI as GitHub Actions
    participant Man as Release manifest
    participant Rep as Clean replay
    Dev->>CI: Push branch or open PR
    CI->>Man: Hash source and environment
    Man->>Rep: Install exact package inputs
    Rep-->>CI: Return tests and import result
    CI-->>Dev: Pass, fail, and actionable logs
~~~

## Common failure modes

- A notebook passes locally because it uses hidden state; run it from a clean
  kernel and save outputs.
- A backtest passes because it uses future data; enforce point-in-time joins and
  purged validation.
- A refactor passes tests but changes units; write dimensional and boundary
  assertions, not only example-value assertions.
- A dependency silently changes; use the manifest and inspect the source hash.

## Competence check

Open the quality workflow, map each step to a local command, intentionally break
a test, observe the failure, restore the invariant, and explain why the
validator is evidence about repository integrity rather than profitability.
