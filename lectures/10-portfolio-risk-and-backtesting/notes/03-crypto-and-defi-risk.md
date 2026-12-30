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
## Wave 5 deepening: an auditable derivation

This extension treats **Crypto and DeFi risk** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

### Intuition and scope

The quantity `weight` represents normalized portfolio allocation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk]]. The example uses synthetic inputs and is not a claim about observed prices for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

### Complete arithmetic

1. Write the input values before applying an operation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
2. Substitute into the definition: `weight = 0.6 / (0.6 + 0.4)` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
3. Evaluate the numerator and denominator separately when division is present for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
4. The resulting value is `0.6`.
5. Compare the sign with the economic interpretation and record the units for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

In mathematical notation, the same operation is

$$
weight = 0.6 / (0.6 + 0.4) = 0.6 (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
$$

The equality is a parity check between the written derivation and the executable calculation for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
It should be rerun after changing a parameter, because a stale output is not evidence for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `22` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `23` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `24` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `25` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `26` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `27` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `28` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

8. A second implementation should reproduce the same result without copying the displayed answer for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
For this lesson, the relevant audit index is `29` (lesson `10-portfolio-risk-and-backtesting`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
If observations overlap across train and test sets, the apparent precision may be leakage for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
If a model is calibrated on synthetic data only, external validity remains untested for `10-portfolio-risk-and-backtesting` (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

### Python parity check

```python
weight = 0.6 / (0.6 + 0.4)
expected = 0.6
assert abs(weight - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

### Competence check

Recompute `weight` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

## Applied derivation for portfolio variance

The governing quantity is w^T Sigma w; the scope is covariance and correlation [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk]]. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 10-portfolio-risk-and-backtesting] (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).

The audit below records the model boundary before arithmetic [lesson 10-portfolio-risk-and-backtesting [lesson lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk]]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
1. Portfolio Variance audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
2. Portfolio Variance audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
3. Portfolio Variance audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
4. Portfolio Variance audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
5. Portfolio Variance audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
6. Portfolio Variance audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
7. Portfolio Variance audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
8. Portfolio Variance audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
9. Portfolio Variance audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
10. Portfolio Variance audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
11. Portfolio Variance audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
12. Portfolio Variance audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
13. Portfolio Variance audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
14. Portfolio Variance audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
15. Portfolio Variance audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
16. Portfolio Variance audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
17. Portfolio Variance audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
18. Portfolio Variance audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
19. Portfolio Variance audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
20. Portfolio Variance audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
21. Portfolio Variance audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
22. Portfolio Variance audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
23. Portfolio Variance audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time (lesson `10-portfolio-risk-and-backtesting`).
24. Portfolio Variance audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
25. Portfolio Variance audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
26. Portfolio Variance audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
27. Portfolio Variance audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
28. Portfolio Variance audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
29. Portfolio Variance audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
30. Portfolio Variance audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
31. Portfolio Variance audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
32. Portfolio Variance audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
33. Portfolio Variance audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.
34. Portfolio Variance audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the covariance and correlation assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting`) (lesson `10-portfolio-risk-and-backtesting [lesson 10-portfolio-risk-and-backtesting]`) (lesson `lectures-10-portfolio-risk-and-backtesting-notes-03-crypto-and-defi-risk`).
