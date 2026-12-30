# Solved problem: provenance invariant

## Assumptions

The manifest fields are canonicalized in a fixed order and SHA-256 is applied
to the exact byte sequence without normalization after hashing.

Given a manifest with revision `rev-a`, data identifier `data-a`, and
configuration `config-a`, construct the canonical byte sequence in that order,
hash it with SHA-256, and record the resulting digest. Repeat the operation
without changing any byte. The two digests must be identical. Append one byte
to the data identifier and repeat; the digest must differ. The invariant is

$$h(\text{same bytes})=\text{same digest},\qquad
h(\text{changed bytes})\ne\text{previous digest}.$$

This proves byte-level provenance, not scientific correctness.
