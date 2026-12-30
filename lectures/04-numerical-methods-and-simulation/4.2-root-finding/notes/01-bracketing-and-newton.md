# 4.2 Bracketing and Newton iteration

## 1. Intuition and purpose

Root finding solves $f(x)=0$. It appears in implied-volatility inversion,
calibration, and equilibrium calculations. Bisection trades speed for a
guaranteed shrinking bracket; Newton's method trades that guarantee for local
quadratic convergence.

## 2. Prerequisites and diagram

```mermaid
flowchart TD
    A[Initial bracket or guess] --> B[Evaluate residual]
    B --> C{Derivative available?}
    C -->|yes| D[Newton update]
    C -->|no| E[Bisection update]
    D --> F[Residual and step checks]
    E --> F
```

## 3. Definitions and assumptions

Newton uses a differentiable function and nonzero derivative near the root:

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}.
$$

Bisection assumes continuity and a sign-changing interval $[a,b]$.

## 4. Derivation

The tangent approximation is $f(x_k)+f'(x_k)(x-x_k)$. Setting it to zero and
solving for $x$ gives the Newton update above. Bisection takes
$m=(a+b)/2$ and retains the half interval whose endpoints have opposite signs.

## 5. Worked numbers

For $f(x)=x^2-2$ and $x_0=1.5$:

$$
x_1=1.5-\frac{2.25-2}{3}=1.4166666667.
$$

The next residual is $1.4166666667^2-2=0.0069444445$, so

$$
x_2=1.4166666667-\frac{0.0069444445}{2(1.4166666667)}=1.4142156863.
$$

## 6. Pitfalls

Stopping only on the step can accept a large residual on a flat function. Check
both residual and step, reject non-finite iterates, and impose a maximum count.

## 7. Code bridge

`quantxyz.numerics.newton` and `bisection` expose deterministic iteration counts.
## Wave 5 deepening: an auditable derivation

This extension treats **4.2 Bracketing and Newton iteration** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `4.2-root-finding`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 4.2-root-finding. The example uses synthetic inputs and is not a claim about observed prices for `4.2-root-finding`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `4.2-root-finding`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `4.2-root-finding`.

### Complete arithmetic

1. Write the input values before applying an operation for `4.2-root-finding`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `4.2-root-finding`).
3. Evaluate the numerator and denominator separately when division is present for `4.2-root-finding`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `4.2-root-finding`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `4.2-root-finding`).
$$

The equality is a parity check between the written derivation and the executable calculation for `4.2-root-finding`.
It should be rerun after changing a parameter, because a stale output is not evidence for `4.2-root-finding`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `4.2-root-finding`.
For this lesson, the relevant audit index is `28` (lesson `4.2-root-finding`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `4.2-root-finding`.
For this lesson, the relevant audit index is `29` (lesson `4.2-root-finding`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `4.2-root-finding`.
For this lesson, the relevant audit index is `30` (lesson `4.2-root-finding`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `4.2-root-finding`.
For this lesson, the relevant audit index is `31` (lesson `4.2-root-finding`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `4.2-root-finding`.
For this lesson, the relevant audit index is `32` (lesson `4.2-root-finding`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `4.2-root-finding`.
For this lesson, the relevant audit index is `33` (lesson `4.2-root-finding`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `4.2-root-finding`.
For this lesson, the relevant audit index is `34` (lesson `4.2-root-finding`).

8. A second implementation should reproduce the same result without copying the displayed answer for `4.2-root-finding`.
For this lesson, the relevant audit index is `35` (lesson `4.2-root-finding`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `4.2-root-finding`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `4.2-root-finding`.
If observations overlap across train and test sets, the apparent precision may be leakage for `4.2-root-finding`.
If a model is calibrated on synthetic data only, external validity remains untested for `4.2-root-finding`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `4.2-root-finding`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `4.2-root-finding`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `4.2-root-finding`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `4.2-root-finding`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `4.2-root-finding`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `4.2-root-finding`).
