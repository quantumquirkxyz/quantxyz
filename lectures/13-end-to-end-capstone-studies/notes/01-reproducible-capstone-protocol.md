# 13.1 Reproducible capstone protocol

## Intuition

A capstone is a research claim plus an executable audit trail. The claim must
state the estimand, data-generating assumptions, comparison, costs, risk, and
falsification rule before results are inspected.

## Protocol

1. State the question and estimand before selecting a model.
2. Pin the data manifest and record SHA-256 checksums.
3. Split data by time and define the information set at each timestamp.
4. Specify the baseline, model, costs, capacity, and risk limits.
5. Run deterministic tests and save figures, metrics, and environment metadata.
6. Reproduce the result from a clean checkout without changing the estimand.

## Worked checksum

The protocol treats the run identity as $R=H(\text{revision}\,\|\,\text{manifest}\,\|\,\text{configuration})$.

For byte strings `abc` and `abc `, the inputs differ by one byte, so their
SHA-256 digests differ. This is why a manifest records the exact file bytes,
not only a filename. A valid capstone reports the digest, revision, command,
and output paths together.

## Limitations

Reproducibility does not establish economic validity. A synthetic experiment
can verify a program while saying nothing about live liquidity or profitability.
