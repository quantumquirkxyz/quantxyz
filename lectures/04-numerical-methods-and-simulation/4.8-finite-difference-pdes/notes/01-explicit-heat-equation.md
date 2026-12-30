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
