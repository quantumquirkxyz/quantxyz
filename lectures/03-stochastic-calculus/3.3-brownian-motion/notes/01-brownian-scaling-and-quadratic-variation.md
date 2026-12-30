# 3.3 Brownian scaling and quadratic variation

## 1. Intuition and purpose

Brownian motion is the continuous-time limit of many small independent shocks.
Its paths are continuous but almost surely nowhere differentiable. In finance,
that roughness produces the quadratic-variation term in Itô's lemma.

## 2. Prerequisites and diagram

Assume normal distributions and variance addition.

```mermaid
flowchart TD
    A[Independent increments] --> B[Variance proportional to elapsed time]
    B --> C[Brownian motion]
    C --> D[Quadratic variation]
```

## 3. Formal definition

$W_0=0$, increments are independent, and
$W_t-W_s\sim N(0,t-s)$ for $0\leq s<t$. For a uniform partition with
$\Delta t=T/n$, quadratic variation is the limit of
$\sum_{i=1}^n(W_{t_i}-W_{t_{i-1}})^2$.

## 4. Derivation

Each increment has second moment $\mathbb E[(\Delta W_i)^2]=\Delta t$.
Therefore the expected sum is

$$
\mathbb E\left[\sum_{i=1}^n(\Delta W_i)^2\right]
=\sum_{i=1}^n\Delta t=n\frac{T}{n}=T.
$$

As the mesh tends to zero, the random sum converges in probability to $T$.
This is written $[W]_T=T$.

## 5. Worked numbers

For $T=2$ and $n=4$, $\Delta t=0.5$. Each increment has variance $0.5$ and
the expected quadratic-variation sum is $4(0.5)=2$.

## 6. Pitfalls

The path variance is $t$, not $\sqrt{t}$. The standard deviation is $\sqrt{t}$.
Quadratic variation is not the same as ordinary variation.

## 7. Code bridge

`quantxyz.stochastic.brownian_motion` generates grid-point paths with the exact
finite-dimensional distribution. The next bridge is Itô integration.
