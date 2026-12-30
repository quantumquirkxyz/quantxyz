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
