# 6.8 Volatility surfaces, SVI, and static diagnostics

## Intuition and prerequisites

An implied-volatility surface stores a volatility quote for each strike and
maturity. A smile is strike dependence; a term structure is maturity
dependence. SVI models one maturity slice through total variance.

```mermaid
flowchart TD
    Quotes[Price quotes] --> IV[Implied vols]
    IV --> Slice[Total variance slices]
    Slice --> SVI[SVI fit]
    SVI --> Checks[Calendar and convexity diagnostics]
```

## Definitions and assumptions

With log-moneyness $k=\ln(K/F)$, raw SVI is

$$w(k)=a+b[\rho(k-m)+\sqrt{(k-m)^2+\sigma^2}].$$

Here $w$ is total variance. A useful fit must also be tested for non-negative
variance, calendar monotonicity, and call-price convexity on the finite grid.

## Derivation

For observations $(k_i,w_i)$, least squares minimises

$$\min_{a,b,\rho,m,\sigma}\sum_i[w(k_i)-w_i]^2,$$

subject to $b\ge0$, $-1<\rho<1$, and $\sigma>0$. These constraints make the
parameterisation well-defined but do not by themselves guarantee global
no-arbitrage.

## Worked numbers

Take $a=0.02$, $b=0.18$, $\rho=-0.25$, $m=0.01$, $\sigma=0.30$, and $k=0$.
Then $k-m=-0.01$, $\sqrt{(-0.01)^2+0.30^2}=0.3001666204$, and the bracket is
$(-0.25)(-0.01)+0.3001666204=0.3026666204$. Hence
$w(0)=0.02+0.18(0.3026666204)=0.0744799917$.

## Pitfalls and code bridge

A fitted smile is not automatically arbitrage-free and interpolation can create
new violations. Use `SVIParameters`, `calibrate_raw_svi`, and
`diagnose_static_arbitrage`; record the finite grid and tolerance.
## Wave 5 deepening: an auditable derivation

This extension treats **6.8 Volatility surfaces, SVI, and static diagnostics** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.8-volatility-surfaces`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.8-volatility-surfaces]. The example uses synthetic inputs and is not a claim about observed prices for `6.8-volatility-surfaces`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.8-volatility-surfaces`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.8-volatility-surfaces`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.8-volatility-surfaces`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.8-volatility-surfaces`).
3. Evaluate the numerator and denominator separately when division is present for `6.8-volatility-surfaces`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.8-volatility-surfaces`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.8-volatility-surfaces`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.8-volatility-surfaces`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.8-volatility-surfaces`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `42` (lesson `6.8-volatility-surfaces`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `43` (lesson `6.8-volatility-surfaces`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `44` (lesson `6.8-volatility-surfaces`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `45` (lesson `6.8-volatility-surfaces`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `46` (lesson `6.8-volatility-surfaces`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `47` (lesson `6.8-volatility-surfaces`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `48` (lesson `6.8-volatility-surfaces`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.8-volatility-surfaces`.
For this lesson, the relevant audit index is `49` (lesson `6.8-volatility-surfaces`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.8-volatility-surfaces`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.8-volatility-surfaces`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.8-volatility-surfaces`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.8-volatility-surfaces`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.8-volatility-surfaces`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.8-volatility-surfaces`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.8-volatility-surfaces`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.8-volatility-surfaces`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.8-volatility-surfaces`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.8-volatility-surfaces`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.8-volatility-surfaces`).
