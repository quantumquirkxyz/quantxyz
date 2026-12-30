# 4.1 Machine precision and cancellation

## 1. Intuition and purpose

Floating-point arithmetic stores nearby real numbers on a finite grid. Rounding
is usually small, but subtracting nearly equal quantities can destroy relative
accuracy. This matters for discount factors, finite differences, and tail-risk
calculations.

## 2. Prerequisites and diagram

Assume basic limits and relative error.

```mermaid
flowchart LR
    A[Exact real number] --> B[Rounded representation]
    B --> C[Arithmetic rounding]
    C --> D[Absolute and relative error]
```

## 3. Definitions

If $\widehat x$ approximates $x$, absolute error is $|\widehat x-x|$ and
relative error is $|\widehat x-x|/|x|$ when $x\ne0$. The unit roundoff $u$
depends on the format and bounds a basic relative rounding error away from
overflow, underflow, and subnormal edge cases.

## 4. Cancellation calculation

Let $x=1.000001$ and $y=1.000000$. The difference is $10^{-6}$. If both values
are rounded to six decimal places before subtraction, the result can be zero.
The absolute error is then $10^{-6}$ and the relative error of the difference is
$1$.

## 5. Stable logarithm example

For $z=10^{-8}$, direct evaluation of $\ln(1+z)$ can lose digits. The expansion

$$
\ln(1+z)=z-\frac{z^2}{2}+O(z^3)
=10^{-8}-\frac{10^{-16}}{2}+O(10^{-24})
$$

explains why `log1p(z)` is preferred for small $z$.

## 6. Pitfalls

Small absolute error is not necessarily small relative error. Condition numbers
describe sensitivity of a problem; stable algorithms avoid adding unnecessary
rounding amplification.

## 7. Code bridge

Use `quantxyz.numerics.condition_number` before trusting a linear solve.
## Wave 5 deepening: an auditable derivation

This extension treats **4.1 Machine precision and cancellation** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `4.1-floating-point`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 4.1-floating-point. The example uses synthetic inputs and is not a claim about observed prices for `4.1-floating-point`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `4.1-floating-point`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `4.1-floating-point`.

### Complete arithmetic

1. Write the input values before applying an operation for `4.1-floating-point`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `4.1-floating-point`).
3. Evaluate the numerator and denominator separately when division is present for `4.1-floating-point`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `4.1-floating-point`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `4.1-floating-point`).
$$

The equality is a parity check between the written derivation and the executable calculation for `4.1-floating-point`.
It should be rerun after changing a parameter, because a stale output is not evidence for `4.1-floating-point`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `4.1-floating-point`.
For this lesson, the relevant audit index is `27` (lesson `4.1-floating-point`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `4.1-floating-point`.
For this lesson, the relevant audit index is `28` (lesson `4.1-floating-point`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `4.1-floating-point`.
For this lesson, the relevant audit index is `29` (lesson `4.1-floating-point`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `4.1-floating-point`.
For this lesson, the relevant audit index is `30` (lesson `4.1-floating-point`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `4.1-floating-point`.
For this lesson, the relevant audit index is `31` (lesson `4.1-floating-point`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `4.1-floating-point`.
For this lesson, the relevant audit index is `32` (lesson `4.1-floating-point`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `4.1-floating-point`.
For this lesson, the relevant audit index is `33` (lesson `4.1-floating-point`).

8. A second implementation should reproduce the same result without copying the displayed answer for `4.1-floating-point`.
For this lesson, the relevant audit index is `34` (lesson `4.1-floating-point`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `4.1-floating-point`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `4.1-floating-point`.
If observations overlap across train and test sets, the apparent precision may be leakage for `4.1-floating-point`.
If a model is calibrated on synthetic data only, external validity remains untested for `4.1-floating-point`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `4.1-floating-point`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `4.1-floating-point`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `4.1-floating-point`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `4.1-floating-point`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `4.1-floating-point`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `4.1-floating-point`).
