# Release reproducibility

This directory records release-level reproducibility evidence. It does not contain market data, credentials, service definitions, or claims of live trading readiness.

## Commands

From a clean checkout:

    python scripts/build_release_manifest.py build --output /tmp/release-manifest.json
    python scripts/build_release_manifest.py verify --manifest /tmp/release-manifest.json --check-revision
    python scripts/reproduce_run.py --manifest /tmp/release-manifest.json -- python -m pytest

The manifest contains the source revision, a schema version, and SHA-256 plus byte-size records for every Git-tracked file except the manifest itself. The manifest builder uses canonical JSON when writing output. The verifier checks the schema, file count, presence, digest, size, and tracked-file coverage.

release-manifest.json is a committed snapshot produced for a release checkpoint. Subsequent commits may intentionally make that snapshot stale. For continuous integration, the workflow regenerates a fresh manifest from the checked-out GITHUB_SHA and verifies that generated artifact instead.

## Boundaries

The runner creates a temporary Python virtual environment, installs the local package, and executes only the command supplied after -- without a shell. It does not deploy services, access credentials, fetch private data, or submit orders. Dependency resolution remains dependent on the package indexes available to the environment; a future hermetic release requires a committed lock file and an independently archived wheelhouse or container digest.
