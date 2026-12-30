# Worked problem: provenance record

A valid record contains `chain=synthetic`, `block=42`, a transaction hash,
contract address, event signature, and decoder version. Hash the canonical JSON
with sorted keys; changing `block` from `42` to `43` changes the digest, so a
replay can reject the altered record instead of silently mixing observations.

## Applied derivation for on-chain provenance

The governing quantity is hash(canonical bytes); the scope is finality, decoding, and protocol risk. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge.

The audit below records the model boundary before arithmetic. A reviewer can therefore distinguish an algebraic identity from an empirical assumption.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice.
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary.
A perturbation check changes one input and records the direction and magnitude of the response.
A data check records source, block or bar timestamp, units, and missing-value policy before estimation.
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration.
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand.
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF.
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability.
