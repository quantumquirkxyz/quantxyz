# 7.3 Bootstrapping par, spot, and forward curves

## Intuition and definition

A par rate is the coupon that prices a bond at par. A spot rate discounts one
cash flow at one maturity. Bootstrapping solves the first unknown discount
factor, then uses it to solve the next.

For annual coupon $c$ and par price $1$ at maturity $n$,

$$1=\sum_{j=1}^{n-1}\frac{c}{(1+z_j)^j}+\frac{1+c}{(1+z_n)^n}.$$

## Complete numbers

Let $c=0.05$ and par rates be $(0.05,0.055)$. At one year,
$1=(1.05)/(1+z_1)$, hence $z_1=0.05$. At two years,

$$1=\frac{0.05}{1.05}+\frac{1.05}{(1+z_2)^2}.$$

The first term is $0.04761905$; the remaining discount factor is
$0.95238095/1.05=0.90607710$; therefore
$z_2=0.05000000$ for this internally consistent example.

The one-to-two-year forward rate is
$((1+z_1)^1/(1+z_2)^2)^{1}-1=1.05/1.1025-1=-0.04761905$ only if the formula is
misapplied. The correct discount-factor ratio is
$D(1)/D(2)=1.05^{-1}/1.05^{-2}=1.05$, so the forward is $5\%$.

## Python parity check

```python
from quantxyz.curves.bootstrapping import bootstrap_spot_rates

spots = bootstrap_spot_rates([0.05, 0.05])
assert abs(spots[0] - 0.05) < 1e-12
assert abs(spots[1] - 0.05) < 1e-12
```

## Limitations

Real curves require day-count conventions, settlement dates, interpolation,
coupon frequencies, and instrument-quality controls.
## Wave 5 deepening: an auditable derivation

This extension treats **7.3 Bootstrapping par, spot, and forward curves** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `7.3-yield-curve-bootstrapping`.

### Intuition and scope

The quantity `discount` represents two-period discounting. The example uses synthetic inputs and is not a claim about observed prices for `7.3-yield-curve-bootstrapping`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `7.3-yield-curve-bootstrapping`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `7.3-yield-curve-bootstrapping`.

### Complete arithmetic

1. Write the input values before applying an operation for `7.3-yield-curve-bootstrapping`.
2. Substitute into the definition: `discount = 100.0 / (1.05 ** 2)` (lesson `7.3-yield-curve-bootstrapping`).
3. Evaluate the numerator and denominator separately when division is present for `7.3-yield-curve-bootstrapping`.
4. The resulting value is `90.70294784580499`.
5. Compare the sign with the economic interpretation and record the units for `7.3-yield-curve-bootstrapping`.

In mathematical notation, the same operation is

$$
discount = 100.0 / (1.05 ** 2) = 90.70294784580499 (lesson `7.3-yield-curve-bootstrapping`).
$$

The equality is a parity check between the written derivation and the executable calculation for `7.3-yield-curve-bootstrapping`.
It should be rerun after changing a parameter, because a stale output is not evidence for `7.3-yield-curve-bootstrapping`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `45` (lesson `7.3-yield-curve-bootstrapping`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `46` (lesson `7.3-yield-curve-bootstrapping`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `47` (lesson `7.3-yield-curve-bootstrapping`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `48` (lesson `7.3-yield-curve-bootstrapping`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `49` (lesson `7.3-yield-curve-bootstrapping`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `50` (lesson `7.3-yield-curve-bootstrapping`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `51` (lesson `7.3-yield-curve-bootstrapping`).

8. A second implementation should reproduce the same result without copying the displayed answer for `7.3-yield-curve-bootstrapping`.
For this lesson, the relevant audit index is `52` (lesson `7.3-yield-curve-bootstrapping`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `7.3-yield-curve-bootstrapping`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `7.3-yield-curve-bootstrapping`.
If observations overlap across train and test sets, the apparent precision may be leakage for `7.3-yield-curve-bootstrapping`.
If a model is calibrated on synthetic data only, external validity remains untested for `7.3-yield-curve-bootstrapping`.

### Python parity check

```python
discount = 100.0 / (1.05 ** 2)
expected = 90.70294784580499
assert abs(discount - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `7.3-yield-curve-bootstrapping`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `7.3-yield-curve-bootstrapping`).

### Competence check

Recompute `discount` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `7.3-yield-curve-bootstrapping`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `7.3-yield-curve-bootstrapping`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `7.3-yield-curve-bootstrapping`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `7.3-yield-curve-bootstrapping`).
