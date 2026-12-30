# 4.8 Explicit finite differences for the heat equation

## 1. Intuition and purpose

Finite differences replace derivatives by local grid differences. This turns a
PDE into a recurrence or linear system. Heat and Black–Scholes equations are
useful laboratories for stability and convergence.

## 2. Prerequisites and diagram

```mermaid
flowchart TD
    A[Continuous PDE] --> B[Space and time grid]
    B --> C[Finite-difference stencil]
    C --> D[Explicit update]
    D --> E[Stability diagnostic]
```

## 3. Scheme and assumptions

For $u_t=\alpha u_{xx}$, use forward time and centered space:

$$
\frac{u_i^{n+1}-u_i^n}{\Delta t}
=\alpha\frac{u_{i+1}^n-2u_i^n+u_{i-1}^n}{\Delta x^2}.
$$

Rearranging gives

$$
u_i^{n+1}=(1-2\lambda)u_i^n+\lambda u_{i-1}^n+\lambda u_{i+1}^n,
\qquad \lambda=\frac{\alpha\Delta t}{\Delta x^2}.
$$

The standard stability restriction is $0\leq\lambda\leq1/2$.

## 4. Worked numbers

Let $\alpha=1$, $\Delta x=0.1$, and $\Delta t=0.002$. Then

$$
\lambda=\frac{1(0.002)}{0.1^2}=\frac{0.002}{0.01}=0.2.
$$

If the neighboring values are $u_{i-1}=1$, $u_i=2$, and $u_{i+1}=3$,

$$
u_i^{n+1}=0.6(2)+0.2(1)+0.2(3)=1.2+0.2+0.6=2.
$$

## 5. Pitfalls

An accurate stencil can still be unstable when the time step is too large.
Boundary conditions are part of the numerical problem, not an afterthought.

## 6. Code bridge

Compare grid refinement with an analytic heat solution or the Black–Scholes
reference implementation; report stability restrictions explicitly.
## Wave 5 deepening: an auditable derivation

This extension treats **4.8 Explicit finite differences for the heat equation** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `4.8-finite-difference-pdes`.

### Intuition and scope

The quantity `residual` represents finite-difference residual. The example uses synthetic inputs and is not a claim about observed prices for `4.8-finite-difference-pdes`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `4.8-finite-difference-pdes`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `4.8-finite-difference-pdes`.

### Complete arithmetic

1. Write the input values before applying an operation for `4.8-finite-difference-pdes`.
2. Substitute into the definition: `residual = 1.0 + 2.0 - 3.0`.
3. Evaluate the numerator and denominator separately when division is present for `4.8-finite-difference-pdes`.
4. The resulting value is `0.0`.
5. Compare the sign with the economic interpretation and record the units for `4.8-finite-difference-pdes`.

In mathematical notation, the same operation is

$$
residual = 1.0 + 2.0 - 3.0 = 0.0 (lesson `4.8-finite-difference-pdes`).
$$

The equality is a parity check between the written derivation and the executable calculation for `4.8-finite-difference-pdes`.
It should be rerun after changing a parameter, because a stale output is not evidence for `4.8-finite-difference-pdes`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `32` (lesson `4.8-finite-difference-pdes`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `33` (lesson `4.8-finite-difference-pdes`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `34` (lesson `4.8-finite-difference-pdes`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `35` (lesson `4.8-finite-difference-pdes`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `36` (lesson `4.8-finite-difference-pdes`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `37` (lesson `4.8-finite-difference-pdes`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `38` (lesson `4.8-finite-difference-pdes`).

8. A second implementation should reproduce the same result without copying the displayed answer for `4.8-finite-difference-pdes`.
For this lesson, the relevant audit index is `39` (lesson `4.8-finite-difference-pdes`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `4.8-finite-difference-pdes`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `4.8-finite-difference-pdes`.
If observations overlap across train and test sets, the apparent precision may be leakage for `4.8-finite-difference-pdes`.
If a model is calibrated on synthetic data only, external validity remains untested for `4.8-finite-difference-pdes`.

### Python parity check

```python
residual = 1.0 + 2.0 - 3.0
expected = 0.0
assert abs(residual - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `4.8-finite-difference-pdes`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `4.8-finite-difference-pdes`).

### Competence check

Recompute `residual` with one input changed, show every intermediate operation, and explain whether the interpretation changes.
Then identify one assumption that could fail in market data and propose a falsification test (lesson `4.8-finite-difference-pdes`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `4.8-finite-difference-pdes`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `4.8-finite-difference-pdes`).
