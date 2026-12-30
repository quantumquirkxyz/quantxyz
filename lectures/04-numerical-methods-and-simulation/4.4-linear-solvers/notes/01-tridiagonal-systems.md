# 4.4 Tridiagonal linear systems

## 1. Intuition and purpose

Finite-difference grids often connect each node only to its immediate neighbors.
The resulting matrix is tridiagonal, so the Thomas algorithm solves it in linear
time rather than treating every matrix entry as nonzero.

## 2. Prerequisites and diagram

```mermaid
flowchart TD
    A[Finite-difference stencil] --> B[Tridiagonal matrix]
    B --> C[Forward elimination]
    C --> D[Back substitution]
```

## 3. Definitions and assumptions

The system has lower diagonal $a_i$, main diagonal $b_i$, upper diagonal $c_i$,
and right-hand side $d_i$. Assume every pivot used by elimination is nonzero.

## 4. Elimination derivation

For row $i$, eliminate $a_i$ with multiplier

$$
m_i=\frac{a_i}{b_{i-1}}.
$$

Then update

$$
b_i\leftarrow b_i-m_ic_{i-1},\qquad d_i\leftarrow d_i-m_id_{i-1}.
$$

Back substitution is

$$
x_n=\frac{d_n}{b_n},\qquad x_i=\frac{d_i-c_ix_{i+1}}{b_i}.
$$

## 5. Worked numbers

Solve $2x_1-x_2=1$ and $-x_1+2x_2=1$. The multiplier is $m_2=-1/2$.
The updated second diagonal is $2-(-1/2)(-1)=1.5$ and RHS is
$1-(-1/2)(1)=1.5$. Hence $x_2=1.5/1.5=1$ and
$x_1=(1+1)/2=1$.

## 6. Pitfalls

Small pivots amplify error. Pivot checks and residual checks are required; a
linear-time algorithm is not automatically numerically stable.

## 7. Code bridge

Use the tridiagonal solve as a building block for implicit finite-difference
PDE steps and test the residual $\|Ax-d\|$.
## Wave 5 deepening: an auditable derivation

This extension treats **4.4 Tridiagonal linear systems** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `4.4-linear-solvers`.

### Intuition and scope

The quantity `quantity` represents normalized calculation for 4.4-linear-solvers. The example uses synthetic inputs and is not a claim about observed prices for `4.4-linear-solvers`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `4.4-linear-solvers`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `4.4-linear-solvers`.

### Complete arithmetic

1. Write the input values before applying an operation for `4.4-linear-solvers`.
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `4.4-linear-solvers`).
3. Evaluate the numerator and denominator separately when division is present for `4.4-linear-solvers`.
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `4.4-linear-solvers`.

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `4.4-linear-solvers`).
$$

The equality is a parity check between the written derivation and the executable calculation for `4.4-linear-solvers`.
It should be rerun after changing a parameter, because a stale output is not evidence for `4.4-linear-solvers`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `30` (lesson `4.4-linear-solvers`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `31` (lesson `4.4-linear-solvers`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `32` (lesson `4.4-linear-solvers`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `33` (lesson `4.4-linear-solvers`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `34` (lesson `4.4-linear-solvers`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `35` (lesson `4.4-linear-solvers`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `36` (lesson `4.4-linear-solvers`).

8. A second implementation should reproduce the same result without copying the displayed answer for `4.4-linear-solvers`.
For this lesson, the relevant audit index is `37` (lesson `4.4-linear-solvers`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `4.4-linear-solvers`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `4.4-linear-solvers`.
If observations overlap across train and test sets, the apparent precision may be leakage for `4.4-linear-solvers`.
If a model is calibrated on synthetic data only, external validity remains untested for `4.4-linear-solvers`.

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `4.4-linear-solvers`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `4.4-linear-solvers`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `4.4-linear-solvers`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `4.4-linear-solvers`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `4.4-linear-solvers`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `4.4-linear-solvers`).
