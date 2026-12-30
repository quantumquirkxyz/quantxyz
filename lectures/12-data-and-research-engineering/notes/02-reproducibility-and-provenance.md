# Reproducibility and provenance

## 1. Reproducibility layers

A result is reproducible only when the relevant layers are preserved:

1. **Source** — repository revision and uncommitted-change status.
2. **Configuration** — parameters, seeds, paths, and feature definitions.
3. **Environment** — interpreter, package versions, operating system, and hardware assumptions.
4. **Data** — source, license, retrieval time, checksum, schema, filters, and revisions.
5. **Execution** — command, logs, exit status, runtime, and random-number policy.
6. **Artifacts** — tables, figures, reports, manifests, and checksums.

A code commit alone is not a complete provenance record.

## 2. Content hashes

For bytes (b), SHA-256 is

$$
h=\operatorname{SHA256}(b).
$$

A manifest can store ((\text{path},\text{size},h)) for every tracked artifact. A verifier recomputes (h) and fails if any byte differs.

The hash identifies content; it does not prove that the content is scientifically correct.

## 3. Stable run identifiers

Let (C) be a canonical serialization of configuration and (S) the source revision. A stable run identifier can be defined as

$$
\text{run\_id}=\operatorname{SHA256}(S\Vert C\Vert D),
$$

where (D) is the data-manifest identifier. Canonical serialization must specify key ordering, encoding, and treatment of whitespace.

## 4. Determinism

A deterministic experiment must control:

- random seed and generator algorithm;
- ordering of inputs;
- floating-point and parallel-reduction behavior;
- time zones and timestamp precision;
- external service responses;
- library and data revisions.

Determinism makes differences diagnosable; it does not eliminate model uncertainty.

## 5. Reproduction test

A clean reproduction should:

1. create a clean environment;
2. install locked dependencies;
3. verify the release manifest;
4. execute the declared command;
5. compare generated artifacts;
6. record any platform-specific tolerances;
7. preserve logs and exit status.
## Wave 5 deepening: an auditable derivation

This extension treats **Reproducibility and provenance** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 12-data-and-research-engineering [lesson 12-data-and-research-engineering [lesson lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance]]. The example uses synthetic inputs and is not a claim about observed prices for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

### Complete arithmetic

1. Write the input values before applying an operation for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
3. Evaluate the numerator and denominator separately when division is present for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
$$

The equality is a parity check between the written derivation and the executable calculation for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
It should be rerun after changing a parameter, because a stale output is not evidence for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `26` (lesson `12-data-and-research-engineering`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `27` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `28` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `29` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `30` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `31` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `32` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

8. A second implementation should reproduce the same result without copying the displayed answer for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
For this lesson, the relevant audit index is `33` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
If observations overlap across train and test sets, the apparent precision may be leakage for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
If a model is calibrated on synthetic data only, external validity remains untested for `12-data-and-research-engineering` (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering`) (lesson `12-data-and-research-engineering [lesson 12-data-and-research-engineering]`) (lesson `lectures-12-data-and-research-engineering-notes-02-reproducibility-and-provenance`).

## Provenance worked calculation

Assume two canonical CSV partitions contain byte strings `alpha` and `beta`.
With separator `|`, the manifest payload is `alpha|beta`, whose byte length is $11$.
The release record stores each partition path, row count, minimum and maximum timestamp, and SHA-256 digest.
Concatenating the two ordered digests produces a release fingerprint; changing partition order changes that fingerprint.
This order sensitivity is useful because a shuffled partition is a different input contract.
The manifest also records UTC normalization, decimal precision, and the missing-value sentinel.
It must not store a local filesystem path as the only source identifier.

For a replay run, compute `input_hash`, `code_revision`, `config_hash`, and `output_hash`.
The run identifier is `sha256(input_hash + code_revision + config_hash)` under a documented encoding.
If input and configuration hashes match but output differs, the defect is likely nondeterminism or environment drift.
If input hashes differ, comparing model metrics is not a controlled reproduction.
If only the code revision differs, the run is a new analysis and must not overwrite the old record.
Partition pruning is safe only when the timestamp predicate agrees with the stored timezone.
A daily UTC partition should not be read as a New York calendar day without an explicit conversion.
The provenance audit reports missing partitions before model execution.
It reports duplicate primary keys before aggregation.
It reports revisions whose publication timestamp is after the declared information boundary.
These checks are release gates, not optional notebook diagnostics.
The model card cites the manifest identifier and the exact replay command.
The publication appendix reports the digest, sample window, and software lockfile.
The replay log distinguishes an input mismatch from an environment mismatch.
That distinction determines whether the artifact is repaired or the claim is withdrawn.
The checksum is recomputed from bytes, never from a display name.
The manifest records schema version before any partition is read.
A missing partition is a failed reproduction, not an empty result.
The final report includes both the expected and observed digest.
