# Worked problem: provenance record

A valid record contains `chain=synthetic`, `block=42`, a transaction hash,
contract address, event signature, and decoder version. Hash the canonical JSON
with sorted keys; changing `block` from `42` to `43` changes the digest, so a
replay can reject the altered record instead of silently mixing observations.
