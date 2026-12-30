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
