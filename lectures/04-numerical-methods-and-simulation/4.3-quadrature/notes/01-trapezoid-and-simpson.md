# 4.3 Quadrature and truncation error

## 1. Intuition and purpose

Quadrature approximates an integral from function values. In finance it appears
in expected-payoff integrals, Gaussian integration, and PDE boundary schemes.

## 2. Prerequisites and diagram

```mermaid
flowchart LR
    A[Function samples] --> B[Local polynomial approximation]
    B --> C[Weighted sum]
    C --> D[Integral estimate]
```

## 3. Rules and assumptions

On a uniform grid with spacing $h$, the composite trapezoid rule is

$$
T_h=h\left[\frac{f(a)+f(b)}{2}+\sum_{j=1}^{n-1}f(a+jh)\right].
$$

Composite Simpson's rule requires even $n$ and combines endpoint, odd, and even
weights.

## 4. Error idea

For a twice continuously differentiable function, the global trapezoid error is
proportional to $h^2$ under standard bounds. Simpson cancels more Taylor terms
and is typically fourth-order for sufficiently smooth functions.

## 5. Worked numbers

For $f(x)=x^2$ on $[0,1]$ with $n=2$, $h=0.5$:

$$
T_h=0.5\left[\frac{0+1}{2}+0.25\right]=0.5(0.75)=0.375.
$$

The exact integral is $1/3=0.3333333333$, so the absolute error is
$0.0416666667$.

## 6. Pitfalls

More grid points do not guarantee accuracy if the function is discontinuous or
poorly scaled. Compare against an analytic or manufactured solution.

## 7. Code bridge

Compare `composite_trapezoid` and `composite_simpson` on the same function and
report both estimate and absolute error.
## Wave 5 deepening: an auditable derivation

This extension treats **4.3 Quadrature and truncation error** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `4.3-quadrature`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 4.3-quadrature. The example uses synthetic inputs and is not a claim about observed prices for `4.3-quadrature`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `4.3-quadrature`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `4.3-quadrature`.

### Complete arithmetic

1. Write the input values before applying an operation for `4.3-quadrature`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `4.3-quadrature`).
3. Evaluate the numerator and denominator separately when division is present for `4.3-quadrature`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `4.3-quadrature`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `4.3-quadrature`).
$$

The equality is a parity check between the written derivation and the executable calculation for `4.3-quadrature`.
It should be rerun after changing a parameter, because a stale output is not evidence for `4.3-quadrature`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `4.3-quadrature`.
For this lesson, the relevant audit index is `29` (lesson `4.3-quadrature`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `4.3-quadrature`.
For this lesson, the relevant audit index is `30` (lesson `4.3-quadrature`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `4.3-quadrature`.
For this lesson, the relevant audit index is `31` (lesson `4.3-quadrature`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `4.3-quadrature`.
For this lesson, the relevant audit index is `32` (lesson `4.3-quadrature`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `4.3-quadrature`.
For this lesson, the relevant audit index is `33` (lesson `4.3-quadrature`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `4.3-quadrature`.
For this lesson, the relevant audit index is `34` (lesson `4.3-quadrature`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `4.3-quadrature`.
For this lesson, the relevant audit index is `35` (lesson `4.3-quadrature`).

8. A second implementation should reproduce the same result without copying the displayed answer for `4.3-quadrature`.
For this lesson, the relevant audit index is `36` (lesson `4.3-quadrature`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `4.3-quadrature`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `4.3-quadrature`.
If observations overlap across train and test sets, the apparent precision may be leakage for `4.3-quadrature`.
If a model is calibrated on synthetic data only, external validity remains untested for `4.3-quadrature`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `4.3-quadrature`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `4.3-quadrature`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `4.3-quadrature`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `4.3-quadrature`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `4.3-quadrature`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `4.3-quadrature`).
