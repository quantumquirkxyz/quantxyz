# Vectors, matrices, quadratic forms, and conditioning

## 1. Objects and notation

A vector (x\in\mathbb{R}^n) is an ordered list of (n) real numbers:
\[
x=(x_1,\ldots,x_n)^\top.
\]
The symbol (x_i) is the (i)-th component, (\top) means transpose, and (n) is the dimension.

A matrix (A\in\mathbb{R}^{m\times n}) has (m) rows and (n) columns. Its entry in row (i), column (j), is (A_{ij}). Matrix multiplication is defined by
\[
(Ax)_i=\sum_{j=1}^{n}A_{ij}x_j.
\]

The Euclidean norm is
\[
\|x\|_2=\sqrt{\sum_{i=1}^{n}x_i^2}.
\]
A portfolio-weight vector (w\) contains holdings, and a covariance matrix (\Sigma\) contains pairwise return covariances. Its variance is the quadratic form
\[
\sigma_p^2=w^\top\Sigma w.
\]

## 2. Expanding a quadratic form step by step

For two assets, let
\[
w=\begin{bmatrix}w_1\\w_2\end{bmatrix},
\qquad
\Sigma=\begin{bmatrix}\sigma_1^2&\sigma_{12}\\\sigma_{12}&\sigma_2^2\end{bmatrix}.
\]

First multiply the matrix and vector:
\[
\Sigma w=
\begin{bmatrix}
\sigma_1^2w_1+\sigma_{12}w_2\\
\sigma_{12}w_1+\sigma_2^2w_2
\end{bmatrix}.
\]

Then left-multiply by (w^\top=[w_1\;w_2]):
\[
w^\top\Sigma w
=w_1(\sigma_1^2w_1+\sigma_{12}w_2)
+w_2(\sigma_{12}w_1+\sigma_2^2w_2).
\]

Distribute:
\[
\sigma_p^2
=\sigma_1^2w_1^2+\sigma_{12}w_1w_2
+\sigma_{12}w_1w_2+\sigma_2^2w_2^2.
\]

Therefore:
\[
\boxed{\sigma_p^2
=w_1^2\sigma_1^2+2w_1w_2\sigma_{12}+w_2^2\sigma_2^2.}
\]

The units are squared return units. The standard deviation is (\sigma_p=\sqrt{\sigma_p^2}), in return units.

## 3. Solving a linear system

Consider (Ax=b), where (A\in\mathbb{R}^{n\times n}), (x\) is unknown, and (b) is known. A solution satisfies every row equation simultaneously.

For
\[
A=\begin{bmatrix}3&1\\1&2\end{bmatrix},
\qquad b=\begin{bmatrix}9\\8\end{bmatrix},
\]
the equations are (3x_1+x_2=9) and (x_1+2x_2=8).

From the first equation, (x_2=9-3x_1). Substitute into the second:
\[
x_1+2(9-3x_1)=8.
\]
Expand:
\[
x_1+18-6x_1=8.
\]
Collect terms:
\[
-5x_1=-10,
\qquad x_1=2.
\]
Back-substitute:
\[
x_2=9-3(2)=3.
\]
Thus (x=(2,3)^\top). The notebook verifies the residual (r=Ax-b) component by component.

## 4. Conditioning and perturbation

A problem is **well-conditioned** if small input changes cause small output changes. It is **ill-conditioned** if small input changes can cause large output changes. This is a property of the mathematical problem, not merely of a particular algorithm.

For a nonsingular matrix, the 2-norm condition number is
\[
\kappa_2(A)=\|A\|_2\,\|A^{-1}\|_2.
\]
Equivalently, using singular values (\sigma_{\max}(A)) and (\sigma_{\min}(A)>0):
\[
\kappa_2(A)=\frac{\sigma_{\max}(A)}{\sigma_{\min}(A)}.
\]

If (Ax=b) and (A(x+\delta x)=b+\delta b) with the same (A), subtraction gives
\[
A\delta x=\delta b,
\qquad
\delta x=A^{-1}\delta b.
\]
Taking norms:
\[
\|\delta x\|\leq\|A^{-1}\|\,\|\delta b\|.
\]
Dividing by (\|x\|\) and relating (\|b\|=\|Ax\|\) yields the standard qualitative bound
\[
\frac{\|\delta x\|}{\|x\|}
\lesssim \kappa(A)\frac{\|\delta b\|}{\|b\|}.
\]
The exact constant depends on the chosen norm and perturbation assumptions; the message is that conditioning amplifies relative input error.

## 5. Optimization connection

A strictly convex quadratic objective can be written
\[
f(w)=\frac12w^\top Qw+c^\top w,
\]
where (Q) is symmetric positive definite, (c) is a coefficient vector, and (w) is the decision vector.

The gradient is
\[
\nabla f(w)=Qw+c.
\]
At an unconstrained minimum, set the gradient to zero:
\[
Qw+c=0.
\]
Therefore:
\[
\boxed{w^*=-Q^{-1}c.}
\]
In practice, solve (Qw=-c) rather than explicitly forming (Q^{-1}), because linear solves are generally more stable and efficient.

## 6. Visual intuition

```mermaid
flowchart LR
  A["Inputs: A, b, Σ"] --> B["Numerical representation"]
  B --> C["Solve or evaluate"]
  C --> D["Residuals and diagnostics"]
  D --> E["Interpretation with units and limits"]
```

## Limitations

Condition numbers diagnose sensitivity; they do not prove that a model is economically correct. Synthetic matrices do not represent a particular market. Floating-point arithmetic, sampling error, and model misspecification must be assessed separately.

## Sources

See [references.md](../references.md).
