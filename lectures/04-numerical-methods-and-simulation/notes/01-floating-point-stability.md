# Floating-Point Arithmetic and Numerical Stability

## Intuition

A computer stores a finite approximation to a real number. Arithmetic therefore
has rounding error, and an algebraically equivalent formula may be much safer
than another. This matters in finance because discount factors, tail
probabilities, and calibration residuals can involve subtraction of nearly equal
numbers.

## Definitions and assumptions

For a floating-point operation, the standard model is

$$
\operatorname{fl}(x\mathbin{\circ}y)=(x\mathbin{\circ}y)(1+\delta),
\qquad |\delta|\leq u,
$$

where $u$ is unit roundoff and $\circ$ is an operation that does not overflow or
underflow. This is an approximation model, not an exact law for exceptional
values.

## Worked calculation

Let $x=1.0000001$ and $y=1.0000000$. Direct subtraction is $x-y=0.0000001$.
If both numbers are first rounded to a coarse precision, the difference can
become zero even though the inputs differ. A stable alternative is to preserve
the small quantity symbolically or use a specialized function such as
`log1p(z)` for $\ln(1+z)$ when $z$ is close to zero.

For $z=10^{-8}$, the exact first-order approximation is

$$
\ln(1+z)=z-\frac{z^2}{2}+O(z^3)
=0.00000001-0.00000000000000005+O(10^{-24}).
$$

The error order is $z^2$, so the approximation is appropriate only after its
range and tolerance have been declared.

## Pitfalls and code bridge

Check units, finite values, condition numbers, and limiting cases. The numerical
modules expose deterministic routines that are tested against analytic answers.
