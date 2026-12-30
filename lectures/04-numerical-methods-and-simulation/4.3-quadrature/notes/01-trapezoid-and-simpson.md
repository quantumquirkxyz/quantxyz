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
