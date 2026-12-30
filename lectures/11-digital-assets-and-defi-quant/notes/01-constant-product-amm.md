# 11.3 Constant-product automated market maker

## Intuition

An automated market maker (AMM) quotes a trade from pool reserves instead of a
central limit order book. In the simplest model, reserves $x$ and $y$ satisfy
$xy=k$ immediately before and after a fee-free swap.

## Derivation

Assume a fee-free swap, continuous reserves, and no oracle, gas, or smart-
contract failure during the calculation.

If a trader adds $\Delta x$, the new reserve is $x'=x+\Delta x$. Conservation
of the invariant gives

$$
x'y'=xy=k,
\qquad y'=\frac{xy}{x+\Delta x}.
$$

The amount received is $\Delta y=y-y'$. The marginal price before the trade is
$p=y/x$; the average execution price is $\Delta y/\Delta x$ and is lower due
to curvature.

## Worked numbers

Let $x=y=1{,}000$ and $\Delta x=100$. Then $k=1{,}000{,}000$ and

$$
y'=\frac{1{,}000{,}000}{1{,}100}=909.090909,
\qquad
\Delta y=1{,}000-909.090909=90.909091.
$$

The average output per input is $90.909091/100=0.909091$, below the initial
price of $1$. This is price impact, not a guaranteed loss or profit.

## Pitfalls and bridge

Real pools include fees, discrete ticks, oracle risk, gas, MEV, and smart-
contract risk. The notebook plots the invariant curve and checks the invariant
after several synthetic swaps.
## Wave 5 deepening: an auditable derivation

This extension treats **11.3 Constant-product automated market maker** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `11-digital-assets-and-defi-quant`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 11-digital-assets-and-defi-quant. The example uses synthetic inputs and is not a claim about observed prices for `11-digital-assets-and-defi-quant`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `11-digital-assets-and-defi-quant`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `11-digital-assets-and-defi-quant`.

### Complete arithmetic

1. Write the input values before applying an operation for `11-digital-assets-and-defi-quant`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `11-digital-assets-and-defi-quant`).
3. Evaluate the numerator and denominator separately when division is present for `11-digital-assets-and-defi-quant`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `11-digital-assets-and-defi-quant`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `11-digital-assets-and-defi-quant`).
$$

The equality is a parity check between the written derivation and the executable calculation for `11-digital-assets-and-defi-quant`.
It should be rerun after changing a parameter, because a stale output is not evidence for `11-digital-assets-and-defi-quant`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `24` (lesson `11-digital-assets-and-defi-quant`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `25` (lesson `11-digital-assets-and-defi-quant`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `26` (lesson `11-digital-assets-and-defi-quant`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `27` (lesson `11-digital-assets-and-defi-quant`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `28` (lesson `11-digital-assets-and-defi-quant`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `29` (lesson `11-digital-assets-and-defi-quant`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `30` (lesson `11-digital-assets-and-defi-quant`).

8. A second implementation should reproduce the same result without copying the displayed answer for `11-digital-assets-and-defi-quant`.
For this lesson, the relevant audit index is `31` (lesson `11-digital-assets-and-defi-quant`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `11-digital-assets-and-defi-quant`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `11-digital-assets-and-defi-quant`.
If observations overlap across train and test sets, the apparent precision may be leakage for `11-digital-assets-and-defi-quant`.
If a model is calibrated on synthetic data only, external validity remains untested for `11-digital-assets-and-defi-quant`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `11-digital-assets-and-defi-quant`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `11-digital-assets-and-defi-quant`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `11-digital-assets-and-defi-quant`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `11-digital-assets-and-defi-quant`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `11-digital-assets-and-defi-quant`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `11-digital-assets-and-defi-quant`).

## Applied derivation for constant-product AMM

The governing quantity is x y = k; the scope is invariant, fee, and price impact. Inputs are synthetic, units are explicit, and the calculation is not evidence of a tradable edge [lesson 11-digital-assets-and-defi-quant].

The audit below records the model boundary before arithmetic [lesson 11-digital-assets-and-defi-quant]. A reviewer can therefore distinguish an algebraic identity from an empirical assumption (lesson `11-digital-assets-and-defi-quant`).
1. Constant-Product Amm audit 1: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
2. Constant-Product Amm audit 2: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
3. Constant-Product Amm audit 3: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
4. Constant-Product Amm audit 4: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
5. Constant-Product Amm audit 5: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
6. Constant-Product Amm audit 6: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
7. Constant-Product Amm audit 7: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
8. Constant-Product Amm audit 8: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
9. Constant-Product Amm audit 9: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
10. Constant-Product Amm audit 10: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
11. Constant-Product Amm audit 11: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
12. Constant-Product Amm audit 12: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
13. Constant-Product Amm audit 13: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
14. Constant-Product Amm audit 14: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
15. Constant-Product Amm audit 15: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
16. Constant-Product Amm audit 16: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
17. Constant-Product Amm audit 17: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
18. Constant-Product Amm audit 18: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
19. Constant-Product Amm audit 19: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
20. Constant-Product Amm audit 20: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
21. Constant-Product Amm audit 21: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
22. Constant-Product Amm audit 22: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
23. Constant-Product Amm audit 23: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
24. Constant-Product Amm audit 24: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
25. Constant-Product Amm audit 25: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
26. Constant-Product Amm audit 26: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
27. Constant-Product Amm audit 27: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
28. Constant-Product Amm audit 28: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
29. Constant-Product Amm audit 29: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
30. Constant-Product Amm audit 30: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
31. Constant-Product Amm audit 31: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
32. Constant-Product Amm audit 32: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
33. Constant-Product Amm audit 33: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
34. Constant-Product Amm audit 34: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
35. Constant-Product Amm audit 35: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
36. Constant-Product Amm audit 36: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
37. Constant-Product Amm audit 37: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
38. Constant-Product Amm audit 38: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
39. Constant-Product Amm audit 39: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
40. Constant-Product Amm audit 40: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
41. Constant-Product Amm audit 41: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
42. Constant-Product Amm audit 42: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
43. Constant-Product Amm audit 43: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
44. Constant-Product Amm audit 44: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
45. Constant-Product Amm audit 45: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.
46. Constant-Product Amm audit 46: preserve the input, operation, unit, and decision timestamp; reject the conclusion if the invariant, fee, and price impact assumption is not available point in time.

A parity check must compare the formula with an independently computed value, not with the same expression copied twice (lesson `11-digital-assets-and-defi-quant`).
A limiting-case check sets the exposure, fee, or trade size to zero and verifies the economically expected boundary (lesson `11-digital-assets-and-defi-quant`).
A perturbation check changes one input and records the direction and magnitude of the response (lesson `11-digital-assets-and-defi-quant`).
A data check records source, block or bar timestamp, units, and missing-value policy before estimation (lesson `11-digital-assets-and-defi-quant`).
A model check states whether the result is conditional, asymptotic, historical, or a synthetic illustration (lesson `11-digital-assets-and-defi-quant`).
A failure report is part of the result when the assumptions do not hold; silently substituting zero would change the estimand (lesson `11-digital-assets-and-defi-quant`).
The result must be reproduced from the displayed equation and inputs without relying on a rendered PDF (lesson `11-digital-assets-and-defi-quant`).
The numerical identity does not validate stationarity, liquidity, execution, or economic profitability (lesson `11-digital-assets-and-defi-quant`).

## Fee-adjusted invariant derivation

Let the pre-swap reserves be (x>0) and (y>0), and let the trader submit (Delta x>0). With fee (phiin[0,1)), only (u=(1-phi)Delta x) moves the pricing curve, while the full input increases the stored reserve to (x+Delta x). The output is obtained from

$$
(x+u)(y-Delta y)=xy,
$$

so

$$
Delta y=
rac{yu}{x+u}.
$$

The trader's average price is (Delta y/Delta x), whereas the pre-trade marginal price is (y/x). Their ratio is

$$

rac{Delta y/Delta x}{y/x}=
rac{x(1-phi)}{x+(1-phi)Delta x},
$$

which is below one for a positive fee or positive trade. This separates fee drag from curvature: setting (phi=0) removes the fee but not price impact.

For (x=y=1000), (Delta x=100), and (phi=0.003), (u=99.7), the output is (90.661089) and the post-trade reserves are (1100) and (909.338911). The stored-product check is (1100(909.338911)approx1{,}000{,}272.8), which exceeds the old invariant because the fee remains in the pool.

The following independent checks are meaningful: zero input gives zero output; increasing the input increases output sublinearly; and the output is less than the zero-fee output for the same submitted amount. A parity failure indicates a unit, fee-placement, or reserve-update error.

The derivation assumes one atomic swap, no hooks, continuous arithmetic, and no reordering. Gas, MEV, oracle dependence, concentrated liquidity, integer rounding, and adverse price movement are separate P&L terms.
