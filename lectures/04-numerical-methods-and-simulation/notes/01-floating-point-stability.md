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
## Wave 5 deepening: an auditable derivation

This extension treats **Floating-Point Arithmetic and Numerical Stability** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation [lesson lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability]]. The example uses synthetic inputs and is not a claim about observed prices for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

### Complete arithmetic

1. Write the input values before applying an operation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
3. Evaluate the numerator and denominator separately when division is present for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
$$

The equality is a parity check between the written derivation and the executable calculation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
It should be rerun after changing a parameter, because a stale output is not evidence for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `4` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `5` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `6` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `7` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `8` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `9` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `10` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

8. A second implementation should reproduce the same result without copying the displayed answer for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
For this lesson, the relevant audit index is `11` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
If observations overlap across train and test sets, the apparent precision may be leakage for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
If a model is calibrated on synthetic data only, external validity remains untested for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-01-floating-point-stability`).

## Conditioning, cancellation, and a reproducible error budget

The forward error of a computed quantity is not determined by rounding alone.
Let (g(x)) be the mathematical map and (widehat{x}=x+delta x) the stored
input.  A first-order perturbation gives

$$
g(widehat{x})-g(x)\approx J_g(x)\delta x.
$$

For a scalar map, the relative condition number is

$$
\kappa_g(x)=\left|\frac{xg'(x)}{g(x)}\right|.
$$

Large (kappa_g) means that accurate arithmetic cannot rescue an ill-posed
input.  Subtraction illustrates the distinction: (g(a,b)=a-b) has absolute
condition number one in each argument, but its relative condition number grows
when (a) and (b) are close because the result is small.

For (a=1.000001) and (b=1.000000), the exact difference is (10^{-6}).
If each input has an absolute error of (5\times10^{-8}), the worst-case error
in the difference is at most (10^{-7}), already a ten-percent relative error.
The problem is conditioning, not a mysterious failure of IEEE arithmetic.

The stable evaluation of (\log(1+x)) uses `log1p(x)` because the library
routine evaluates the small increment without first discarding it in the
addition.  Likewise, `expm1(x)` is preferable to `exp(x)-1` near zero.
These choices matter in discount-factor differences and continuously compounded
returns, where a small residual may be economically meaningful.

An implementation should record the precision, rounding mode, input scale,
condition proxy, and tolerance.  A useful audit compares the direct formula,
the stable formula, and a high-precision reference on a grid of small inputs.
The acceptance criterion should be an error bound chosen before inspecting the
result, not a tolerance widened after a discrepancy appears.

The limiting cases are diagnostic: as (x\to0), `log1p(x)` should approach
(x); as (x\to0), `expm1(x)` should approach (x); and rescaling all cash
flows by a positive constant should rescale a linear valuation by that constant.
Violating these checks usually indicates cancellation, overflow, or an incorrect
unit conversion.  A finite output is therefore necessary but not sufficient.
The error budget should distinguish input uncertainty, conditioning, rounding,
and algorithmic truncation instead of combining them into one unexplained
decimal discrepancy.
