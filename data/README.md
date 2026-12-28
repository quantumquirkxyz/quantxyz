# Data contract

Raw and downloaded datasets are intentionally excluded from Git. This directory documents the data required by projects and notebooks.

Every dataset specification must record:

- provider and exact endpoint or file identifier;
- retrieval timestamp and timezone;
- frequency, calendar, timezone, and units;
- adjustment policy and corporate-action treatment;
- point-in-time availability and revision policy;
- schema, primary key, and missing-value semantics;
- license and redistribution constraints;
- checksum or immutable version identifier.

Use a project-specific manifest under projects/<name>/data/ and store local data outside version control.
