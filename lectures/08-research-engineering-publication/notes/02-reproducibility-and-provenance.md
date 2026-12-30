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
