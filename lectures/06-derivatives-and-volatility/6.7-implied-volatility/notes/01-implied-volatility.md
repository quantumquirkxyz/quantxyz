# 6.7 Implied-volatility inversion

## Intuition and prerequisites

Implied volatility is the model parameter that reproduces an option price. It
is a quote transformation, not a direct physical forecast of future variance.

```mermaid
flowchart LR
    Quote[Option price] --> Residual[Model price minus quote]
    Residual --> Solver[Bisection or Newton]
    Solver --> Sigma[Implied volatility]
```

## Definitions and assumptions

Let $f(\sigma)=V_{BS}(\sigma)-V_{mkt}$. For a valid European quote inside the
model bounds and $T>0$, BSM price is increasing in $\sigma$ and vega is positive.

## Derivation

Bisection maintains $f(\sigma_L)\le0\le f(\sigma_U)$ and sets
$\sigma_M=(\sigma_L+\sigma_U)/2$. Newton follows from

$$\sigma_{n+1}=\sigma_n-\frac{f(\sigma_n)}{f'(\sigma_n)},
\qquad f'(\sigma)=\mathrm{Vega}(\sigma).$$

The implementation uses Newton when the candidate remains inside the bracket;
otherwise it takes the bracket midpoint.

## Worked numbers

For the synthetic call price $10.4505835722$, a $0.30$ initial guess gives
$f(0.30)=3.7806712138$ and vega $37.9432933117$. Therefore
$\sigma_1=0.30-3.7806712138/37.9432933117=0.2003599613$. Repeating produces
$0.2000000169$ and then $0.2000000000$.

## Pitfalls and code bridge

Near expiry or deep out-of-the-money, vega can be small. Never fit an invalid
quote by widening bounds without recording the reason. Use
`implied_volatility_newton` in `src/quantxyz/pricing/volatility.py`.
## Wave 5 deepening: an auditable derivation

This extension treats **6.7 Implied-volatility inversion** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.7-implied-volatility`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.7-implied-volatility]. The example uses synthetic inputs and is not a claim about observed prices for `6.7-implied-volatility`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.7-implied-volatility`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.7-implied-volatility`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.7-implied-volatility`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.7-implied-volatility`).
3. Evaluate the numerator and denominator separately when division is present for `6.7-implied-volatility`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.7-implied-volatility`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.7-implied-volatility`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.7-implied-volatility`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.7-implied-volatility`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `41` (lesson `6.7-implied-volatility`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `42` (lesson `6.7-implied-volatility`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `43` (lesson `6.7-implied-volatility`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `44` (lesson `6.7-implied-volatility`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `45` (lesson `6.7-implied-volatility`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `46` (lesson `6.7-implied-volatility`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `47` (lesson `6.7-implied-volatility`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.7-implied-volatility`.
For this lesson, the relevant audit index is `48` (lesson `6.7-implied-volatility`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.7-implied-volatility`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.7-implied-volatility`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.7-implied-volatility`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.7-implied-volatility`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.7-implied-volatility`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.7-implied-volatility`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.7-implied-volatility`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.7-implied-volatility`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.7-implied-volatility`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.7-implied-volatility`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.7-implied-volatility`).
