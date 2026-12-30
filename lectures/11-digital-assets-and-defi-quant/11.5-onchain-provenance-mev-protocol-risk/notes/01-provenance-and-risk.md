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

## Applied derivation for on-chain provenance

The governing quantity is hash(canonical bytes); the scope is finality, decoding, and protocol risk. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11.5-onchain-provenance-mev-protocol-risk].

The audit below records the model boundary before arithmetic [lesson 11.5-onchain-provenance-mev-protocol-risk]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11.5-onchain-provenance-mev-protocol-risk`).

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11.5-onchain-provenance-mev-protocol-risk`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11.5-onchain-provenance-mev-protocol-risk`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11.5-onchain-provenance-mev-protocol-risk`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11.5-onchain-provenance-mev-protocol-risk`).

## Beginner bridge for 11.5 On-chain provenance and protocol risk

The lesson on 11 5 on chain provenance and protocol risk asks which observable or state variable is being measured.
For 11 5 on chain provenance and protocol risk, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 11 5 on chain provenance and protocol risk should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 11 5 on chain provenance and protocol risk] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 11 5 on chain provenance and protocol risk, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 11 5 on chain provenance and protocol risk connected to the research question.

### Numerical bridge

For 11 5 on chain provenance and protocol risk, use a reference input of 9 units and a perturbed input of 10 units.
The absolute change for 11 5 on chain provenance and protocol risk is one unit, while the relative change is $1/9=0.1111$.
For 11 5 on chain provenance and protocol risk, this distinction matters whenever scale or units affect interpretation.

For 11 5 on chain provenance and protocol risk, the hand calculation is

$$
\Delta x=(10)-9=1.
$$

For 11 5 on chain provenance and protocol risk, the limiting case is obtained by setting the perturbation to zero.
The expected output for 11 5 on chain provenance and protocol risk is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 11 5 on chain provenance and protocol risk, record the sampling frequency and timezone before calculating.
For 11 5 on chain provenance and protocol risk, record whether observations are synthetic, historical, or live.
For 11 5 on chain provenance and protocol risk, state whether parameters are known, estimated, or calibrated.
For 11 5 on chain provenance and protocol risk, state which data were available at the decision timestamp.
For 11 5 on chain provenance and protocol risk, declare the currency, unit scale, and annualization convention.
For 11 5 on chain provenance and protocol risk, distinguish a conditional model statement from an empirical claim.
For 11 5 on chain provenance and protocol risk, write the boundary case that should be true at zero exposure.
For 11 5 on chain provenance and protocol risk, write the perturbation whose direction has a known interpretation.
For 11 5 on chain provenance and protocol risk, store the configuration and random seed when randomness is used.
For 11 5 on chain provenance and protocol risk, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 11 5 on chain provenance and protocol risk | Failure signal | 11 5 on chain provenance and protocol risk |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 11 5 on chain provenance and protocol risk |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 11 5 on chain provenance and protocol risk |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 11 5 on chain provenance and protocol risk |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 11 5 on chain provenance and protocol risk |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 11 5 on chain provenance and protocol risk |

### Implementation bridge

For 11 5 on chain provenance and protocol risk, connect the equation to the matching function under `src/quantxyz/`.
For 11 5 on chain provenance and protocol risk, test one analytical value and one invalid input. For 11 5 on chain provenance and protocol risk, compare
the library output with an independently written reference, not a copied expression.
For 11 5 on chain provenance and protocol risk, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 11 5 on chain provenance and protocol risk, a plausible result can still fail because the sample was revised after
the decision time. For 11 5 on chain provenance and protocol risk, dependence can invalidate an independent-error
formula. For 11 5 on chain provenance and protocol risk, omitted fees or constraints can reverse an economic conclusion.
For 11 5 on chain provenance and protocol risk, a calibrated parameter can fit the sample while failing out of sample.
For 11 5 on chain provenance and protocol risk, synthetic data can verify a code path but cannot prove a market edge.
For 11 5 on chain provenance and protocol risk, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 11 5 on chain provenance and protocol risk, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 11 5 on chain provenance and protocol risk, recompute the example after increasing the reference input by 10%.
For 11 5 on chain provenance and protocol risk, explain whether the absolute and relative conclusions agree. For
11 5 on chain provenance and protocol risk, add a test for the zero-input boundary and one test for a non-finite value.
For 11 5 on chain provenance and protocol risk, finish with one sentence describing what this note does not prove.

## Additional worked checks for 11.5 On-chain provenance and protocol risk

For 11 5 on chain provenance and protocol risk, calculate the output with the reference input and write the unit beside the result.
For 11 5 on chain provenance and protocol risk, repeat the calculation after increasing the first input by one percent.
For 11 5 on chain provenance and protocol risk, compare the absolute response with the response measured in relative units.
For 11 5 on chain provenance and protocol risk, identify the parameter that controls scale and the parameter that controls direction.
For 11 5 on chain provenance and protocol risk, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 11 5 on chain provenance and protocol risk, verify that the data timestamp precedes the decision timestamp.
For 11 5 on chain provenance and protocol risk, test a zero-exposure case and record the expected limiting value.
For 11 5 on chain provenance and protocol risk, test a negative or invalid input and require an explicit failure.
For 11 5 on chain provenance and protocol risk, inspect whether rounding changes the sign of the final quantity.
For 11 5 on chain provenance and protocol risk, preserve the unrounded intermediate value in the notebook output.
For 11 5 on chain provenance and protocol risk, compare the implementation with a second independently written calculation.
For 11 5 on chain provenance and protocol risk, report the tolerance before comparing floating-point values.
For 11 5 on chain provenance and protocol risk, record the random seed only when a random draw is actually used.
For 11 5 on chain provenance and protocol risk, document the sample frequency and timezone in the experiment metadata.
For 11 5 on chain provenance and protocol risk, distinguish a model assumption from a fact observed in data.
For 11 5 on chain provenance and protocol risk, explain which failure mode would make the formula economically misleading.
For 11 5 on chain provenance and protocol risk, add a sensitivity row for a small positive perturbation.
For 11 5 on chain provenance and protocol risk, add a sensitivity row for a small negative perturbation.
For 11 5 on chain provenance and protocol risk, verify that units remain consistent after annualization or rescaling.
For 11 5 on chain provenance and protocol risk, state whether dependence between observations changes the uncertainty calculation.
For 11 5 on chain provenance and protocol risk, identify a possible look-ahead path and the timestamp check that blocks it.
For 11 5 on chain provenance and protocol risk, identify a possible survivorship path and the universe check that blocks it.
For 11 5 on chain provenance and protocol risk, state what synthetic data can test and what it cannot establish.
For 11 5 on chain provenance and protocol risk, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 11 5 on chain provenance and protocol risk, write one unit test for a known analytical value.
For 11 5 on chain provenance and protocol risk, write one invariant test for a boundary or conservation relationship.
For 11 5 on chain provenance and protocol risk, write one negative test for malformed input.
For 11 5 on chain provenance and protocol risk, store the configuration hash beside the output artifact.
For 11 5 on chain provenance and protocol risk, reproduce the calculation from a clean checkout before interpreting it.
For 11 5 on chain provenance and protocol risk, finish by stating the evidence threshold required for a stronger claim.
