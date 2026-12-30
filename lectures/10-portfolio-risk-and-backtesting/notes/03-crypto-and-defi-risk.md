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
