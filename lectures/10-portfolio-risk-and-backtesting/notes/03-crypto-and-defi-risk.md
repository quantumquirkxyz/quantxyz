# Crypto and DeFi risk

## Assumptions

Reserves, prices, and fees are synthetic inputs, and the displayed
constant-product rule is assumed to be operative for each illustrative step.
Oracle, custody, smart-contract, governance, and network risks are separate.

## 1. Risk taxonomy

Digital-asset research must distinguish at least:

- market and volatility risk;
- liquidity and fragmentation risk;
- exchange/custody and counterparty risk;
- smart-contract and upgrade risk;
- oracle and price-manipulation risk;
- bridge and cross-chain risk;
- stablecoin depeg risk;
- liquidation and leverage risk;
- governance and administrative-key risk;
- operational and data-availability risk;
- legal and jurisdictional risk.

These risks are not captured by a covariance matrix alone.

## 2. Protocol exposure

For a protocol position, define an exposure vector (x) over risk factors. A simple scenario loss is

$$
L(s)=x^\top\Delta v(s)+L_{\text{operational}}(s)+L_{\text{liquidity}}(s),
$$

where (Delta v(s)) is the scenario change in market value. The additive form is a modelling approximation; interactions can be nonlinear.

## 3. Automated market makers

For a constant-product pool with reserves (x,y>0),

$$
xy=k.
$$

A trade changing (x) to (x+\Delta x) implies, before fees,

$$
y_{new}=\frac{k}{x+\Delta x},
\qquad
\Delta y=y-y_{new}.
$$

The effective execution price is (Delta y/\Delta x), not necessarily the displayed marginal price (y/x). Price impact increases with trade size.

## 4. DeFi-specific limitations

Public chain data is not automatically complete or point-in-time clean. Blocks can be reorganized, indexers can disagree, contracts can upgrade, and economic ownership can differ from address ownership. A research manifest must record chain, block range, RPC/indexer, decoding version, and reorganization policy.

The BIS identifies congestion, fees, fragmentation, de-facto centralization, and amplified traditional financial risks as structural concerns in crypto/DeFi. These are risk hypotheses to investigate, not universal claims about every protocol.

## Exercise

For reserves (x=1{,}000) tokens and (y=2{,}000) quote units, calculate (k), the new quote reserve after a (100)-token trade, the quote output, and the average execution price. State that fees are excluded.

## Beginner bridge for Crypto and DeFi risk

The lesson on crypto and defi risk asks which observable or state variable is being measured.
For crypto and defi risk, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of crypto and defi risk should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for crypto and defi risk] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For crypto and defi risk, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for crypto and defi risk connected to the research question.

### Numerical bridge

For crypto and defi risk, use a reference input of 10 units and a perturbed input of 11 units.
The absolute change for crypto and defi risk is one unit, while the relative change is $1/10=0.1000$.
For crypto and defi risk, this distinction matters whenever scale or units affect interpretation.

For crypto and defi risk, the hand calculation is

$$
\Delta x=(11)-10=1.
$$

For crypto and defi risk, the limiting case is obtained by setting the perturbation to zero.
The expected output for crypto and defi risk is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For crypto and defi risk, record the sampling frequency and timezone before calculating.
For crypto and defi risk, record whether observations are synthetic, historical, or live.
For crypto and defi risk, state whether parameters are known, estimated, or calibrated.
For crypto and defi risk, state which data were available at the decision timestamp.
For crypto and defi risk, declare the currency, unit scale, and annualization convention.
For crypto and defi risk, distinguish a conditional model statement from an empirical claim.
For crypto and defi risk, write the boundary case that should be true at zero exposure.
For crypto and defi risk, write the perturbation whose direction has a known interpretation.
For crypto and defi risk, store the configuration and random seed when randomness is used.
For crypto and defi risk, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for crypto and defi risk | Failure signal | crypto and defi risk |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | crypto and defi risk |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | crypto and defi risk |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | crypto and defi risk |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | crypto and defi risk |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | crypto and defi risk |

### Implementation bridge

For crypto and defi risk, connect the equation to the matching function under `src/quantxyz/`.
For crypto and defi risk, test one analytical value and one invalid input. For crypto and defi risk, compare
the library output with an independently written reference, not a copied expression.
For crypto and defi risk, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For crypto and defi risk, a plausible result can still fail because the sample was revised after
the decision time. For crypto and defi risk, dependence can invalidate an independent-error
formula. For crypto and defi risk, omitted fees or constraints can reverse an economic conclusion.
For crypto and defi risk, a calibrated parameter can fit the sample while failing out of sample.
For crypto and defi risk, synthetic data can verify a code path but cannot prove a market edge.
For crypto and defi risk, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For crypto and defi risk, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For crypto and defi risk, recompute the example after increasing the reference input by 10%.
For crypto and defi risk, explain whether the absolute and relative conclusions agree. For
crypto and defi risk, add a test for the zero-input boundary and one test for a non-finite value.
For crypto and defi risk, finish with one sentence describing what this note does not prove.

## Additional worked checks for Crypto and DeFi risk

For crypto and defi risk, calculate the output with the reference input and write the unit beside the result.
For crypto and defi risk, repeat the calculation after increasing the first input by one percent.
For crypto and defi risk, compare the absolute response with the response measured in relative units.
For crypto and defi risk, identify the parameter that controls scale and the parameter that controls direction.
For crypto and defi risk, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For crypto and defi risk, verify that the data timestamp precedes the decision timestamp.
For crypto and defi risk, test a zero-exposure case and record the expected limiting value.
For crypto and defi risk, test a negative or invalid input and require an explicit failure.
For crypto and defi risk, inspect whether rounding changes the sign of the final quantity.
For crypto and defi risk, preserve the unrounded intermediate value in the notebook output.
For crypto and defi risk, compare the implementation with a second independently written calculation.
For crypto and defi risk, report the tolerance before comparing floating-point values.
For crypto and defi risk, record the random seed only when a random draw is actually used.
For crypto and defi risk, document the sample frequency and timezone in the experiment metadata.
For crypto and defi risk, distinguish a model assumption from a fact observed in data.
For crypto and defi risk, explain which failure mode would make the formula economically misleading.
For crypto and defi risk, add a sensitivity row for a small positive perturbation.
For crypto and defi risk, add a sensitivity row for a small negative perturbation.
For crypto and defi risk, verify that units remain consistent after annualization or rescaling.
For crypto and defi risk, state whether dependence between observations changes the uncertainty calculation.
For crypto and defi risk, identify a possible look-ahead path and the timestamp check that blocks it.
For crypto and defi risk, identify a possible survivorship path and the universe check that blocks it.
For crypto and defi risk, state what synthetic data can test and what it cannot establish.
For crypto and defi risk, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For crypto and defi risk, write one unit test for a known analytical value.
For crypto and defi risk, write one invariant test for a boundary or conservation relationship.
For crypto and defi risk, write one negative test for malformed input.
For crypto and defi risk, store the configuration hash beside the output artifact.
For crypto and defi risk, reproduce the calculation from a clean checkout before interpreting it.
For crypto and defi risk, finish by stating the evidence threshold required for a stronger claim.
