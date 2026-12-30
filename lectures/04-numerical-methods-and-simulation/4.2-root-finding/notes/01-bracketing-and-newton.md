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
