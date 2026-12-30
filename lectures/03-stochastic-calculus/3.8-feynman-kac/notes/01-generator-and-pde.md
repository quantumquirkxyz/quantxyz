# 3.8 Generators, Fokker–Planck, and Feynman–Kac

## 1. Intuition and purpose

An SDE describes random paths. A generator describes the instantaneous change
of expected test functions, while a forward equation evolves densities and a
backward equation evolves values. Feynman–Kac connects discounted expectations
to PDE solutions used in pricing.

## 2. Prerequisites and diagram

Assume Itô's lemma and conditional expectations.

```mermaid
flowchart TD
    A[SDE coefficients] --> B[Generator]
    B --> C[Forward density equation]
    B --> D[Backward value equation]
    D --> E[Discounted expectation]
```

## 3. Generator

For $dX_t=a(X_t,t)dt+b(X_t,t)dW_t$ and smooth $f$,

$$
\mathcal Lf=a f_x+\frac12b^2f_{xx}.
$$

The forward density $p$ satisfies

$$
\partial_t p=-\partial_x(ap)+\frac12\partial_{xx}(b^2p).
$$

The backward value $u$ satisfies $u_t+\mathcal Lu=0$ in the simplest
undiscounted terminal-value problem.

## 4. Feynman–Kac form

For short rate $r$ and terminal payoff $g$, define

$$
u(t,x)=\mathbb E_{t,x}\left[e^{-\int_t^T r_sds}g(X_T)\right].
$$

Under regularity and boundary conditions, $u$ solves

$$
u_t+\mathcal Lu-r u=0,\qquad u(T,x)=g(x).
$$

## 5. Worked numbers

For deterministic drift $a=0.1$, zero diffusion, and $f(x)=x^2$, the generator
is $\mathcal Lf=0.1(2x)=0.2x$. At $x=3$, the instantaneous expected change is
$0.2(3)=0.6$ per unit time.

## 6. Pitfalls

Forward and backward equations use different derivatives and boundary
conditions. A PDE identity requires regularity and a well-posed domain; a formal
substitution alone is not a proof.

## 7. Code bridge

The finite-difference pricing module is a numerical backward-PDE example. Its
grid must be checked for stability and convergence against a reference.
