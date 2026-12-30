# Reproducibility: from configuration to run identity

## 1. The identity problem

A result is reproducible only when a second execution can identify the same
source code, configuration, input data, random-state declaration, and relevant
runtime environment. A timestamp or a human-readable experiment name is not a
sufficient identity: two runs with the same name can use different code or
data, and two runs with different timestamps can be mathematically identical.

For a configuration object (C), `quantxyz` creates a canonical JSON byte
string

\[
  b(C)=\operatorname{UTF8}(\operatorname{JSON}(C;
       \operatorname{sort\_keys}=\text{true},
       \operatorname{separators}=(',', ':'))).
\]

The configuration digest is

\[
  H_C = \operatorname{SHA256}(b(C)).
\]

Sorting keys makes dictionary insertion order irrelevant. Compact separators
remove formatting whitespace. The current implementation uses `default=str`
for values that are not natively JSON serializable; therefore callers must not
silently pass objects whose string representation is unstable or lossy. The
safe research convention is to convert dates, enums, arrays, and paths to
explicit scalar or list values before hashing.

## 2. Run identifier

The run identity includes four lineage inputs:

\[
  R = \operatorname{trunc}_{16}\left(
      \operatorname{SHA256}(b(\{G,C,D,S\}))\right),
\]

where (G) is the source revision, (C) is the configuration, (D) is an
immutable data-manifest identifier, and (S) is the declared seed. The 16-hex
identifier is convenient for paths and logs, but it is not a replacement for
storing the full configuration digest and complete manifest.

Changing any of (G,C,D,S) should be treated as a new run. In particular,
changing only the seed creates a new stochastic realization and must not be
silently pooled with the original result.

## 3. Minimal lineage record

Store a machine-readable record beside every result:

```yaml
run_id: 2c7e...          # derived identifier, not manually assigned
git_commit: <full SHA>
configuration_hash: <full SHA-256>
configuration_path: configs/experiment.yaml
data_manifest: data/manifests/EXP-YYYY-NNN.yaml
seed: 20261228
environment:
  python: "3.11.x"
  platform: "<captured platform>"
  dependencies_lock: <path or digest>
outputs:
  metrics: reports/metrics.json
  figures: reports/figures/
status: reproduced|partially_reproduced|failed
limitations: []
```

`environment_snapshot()` currently records Python and platform versions. This
is intentionally a minimal local contract, not a complete environment lock.
For numerical reproduction, pin the dependency set separately (for example
with a lock file or container digest) and record hardware-sensitive assumptions
when they matter.

## 4. Reproduction procedure

1. Check out the recorded commit in an isolated working tree.
2. Verify the data-manifest digest and access the exact immutable input files.
3. Recreate the declared environment and verify package versions.
4. Load the configuration and recompute `configuration_hash`.
5. Recompute `build_run_id` from the recorded four-tuple.
6. Run the declared command with the recorded seed.
7. Compare outputs using a declared tolerance. Exact floating-point equality is
   not a universal requirement; the tolerance must be justified by the
   algorithm, precision, and hardware.
8. Record differences rather than overwriting the original result.

The repository currently implements steps 4 and 5 as pure functions and tests
their determinism. Steps 1–3 and 6–8 require a caller-defined execution
environment, immutable data storage, and a comparison policy.

## 5. Common failure modes

- **Configuration drift:** a default changes but the experiment name does not.
- **Data drift:** a vendor revises history or a file is replaced in place.
- **Look-ahead:** a feature uses information unavailable at its timestamp.
- **Seed ambiguity:** a seed is recorded but not passed to every stochastic
  component.
- **Floating-point assumptions:** platform or library changes alter numerical
  results.
- **Partial provenance:** a figure is published without its generating run.

The remedy is not to claim perfect determinism. The remedy is to record the
inputs, quantify acceptable differences, and make non-reproduction visible.
