# Data manifests

A manifest is the immutable identity card for a dataset snapshot. It records provider, access date, coverage, timezone, schema version, file hashes, licensing, quality rules, and transformation lineage.

Store manifests in Git; store large raw and processed datasets outside Git. Never overwrite a raw snapshot. Create a new manifest version instead.
