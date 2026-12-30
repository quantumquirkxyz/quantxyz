# 3.4 Itô integrals and Itô isometry

## 1. Intuition and purpose

An Itô integral accumulates random shocks after multiplying each shock by a
coefficient known just before that shock. This “past-only” rule is the source of
adaptedness and prevents using future information in a model.

## 2. Prerequisites and diagram

Assume Brownian increments and squared-integrable random variables.

```mermaid
flowchart LR
    A[Predictable coefficient] --> C[Coefficient times Brownian increment]
    B[Independent shock] --> C
    C --> D[Itô integral]
```

## 3. Definition and assumptions

For a step process $H_t=H_i$ on $(t_i,t_{i+1}]$, define

$$
\int_0^T H_t\,dW_t=\sum_{i=0}^{n-1}H_i(W_{t_{i+1}}-W_{t_i}),
$$

where $H_i$ is measurable using information available at $t_i$ and
$\mathbb E[\int_0^T H_t^2dt]<\infty$.

## 4. Itô isometry derivation

For independent increments, cross terms have zero expectation. Thus

$$
\begin{aligned}
\mathbb E\left[\left(\sum_iH_i\Delta W_i\right)^2\right]
&=\sum_i\mathbb E[H_i^2(\Delta W_i)^2]\\
&=\sum_i\mathbb E[H_i^2]\Delta t_i\\
&=\mathbb E\left[\int_0^T H_t^2dt\right].
\end{aligned}
$$

## 5. Worked numbers

Let $H_t=2$ on $[0,1]$. Then the integral is $2W_1$, its mean is zero, and

$$
\mathbb E[(2W_1)^2]=4\operatorname{Var}(W_1)=4.
$$

The isometry gives the same answer: $\int_0^1 2^2dt=4$.

## 6. Pitfalls

Using $H_{i+1}$ instead of $H_i$ can introduce future information. The isometry
requires square integrability; it does not say the integral is deterministic.

## 7. Code bridge

Use deterministic arrays of increments to test step-process sums before moving
to continuous-time limits.
