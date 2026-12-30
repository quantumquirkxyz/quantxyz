# 11.5 On-chain provenance and protocol risk

## Intuition and definition

An on-chain observation is reproducible only when the researcher records the
chain, block number, transaction hash, contract address, event signature, and
decoder version. A protocol-risk record should separately identify custody,
oracle, bridge, smart-contract, and finality dependencies.

## Complete checksum example

For the byte string `quantxyz`, SHA-256 is computed as

$$H=\operatorname{SHA256}(\texttt{quantxyz}).$$

The digest is a 64-character hexadecimal string. Any one-byte change produces
a different digest with overwhelming probability; it does not prove the data
is economically correct.

## Python parity check

```python
from hashlib import sha256

digest = sha256(b"quantxyz").hexdigest()
assert len(digest) == 64
assert digest == sha256(b"quantxyz").hexdigest()
```

## Limitations

Hashes establish byte identity, not truth. MEV, reorgs, proxy upgrades,
oracle manipulation, and undocumented off-chain dependencies require separate
controls and adversarial testing.
