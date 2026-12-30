# 3.5 Itô's lemma: the logarithm of GBM

## 1. Intuition and purpose

Itô's lemma is the stochastic analogue of the chain rule. Unlike ordinary
calculus, Brownian increments satisfy $(dW_t)^2=dt$, so a second derivative
survives. This correction is central to log returns and derivative pricing.

## 2. Prerequisites and diagram

Assume a one-dimensional SDE and twice differentiable $f$.

```mermaid
flowchart TD
    A[SDE for S] --> B[First derivative term]
    A --> C[Second derivative and quadratic variation]
    B --> D[Itô differential for f(S)]
    C --> D
```

## 3. Formula and assumptions

If $dX_t=a(X_t,t)dt+b(X_t,t)dW_t$, then

$$
df(X_t,t)=\left(f_t+af_x+\frac12b^2f_{xx}\right)dt+b f_xdW_t.
$$

Coefficients are assumed regular enough for the stated solution and integrable
enough for the stochastic terms to exist.

## 4. Derivation for $f(s)=\ln s$

For GBM, $a=\mu S_t$ and $b=\sigma S_t$. Since
$f_s=1/S_t$ and $f_{ss}=-1/S_t^2$,

$$
\begin{aligned}
d\ln(S_t)
&=\frac{1}{S_t}(\mu S_tdt+\sigma S_tdW_t)
+\frac12\left(-\frac{1}{S_t^2}\right)\sigma^2S_t^2dt\\
&=\left(\mu-\frac12\sigma^2\right)dt+\sigma dW_t.
\end{aligned}
$$

## 5. Worked numbers

For $\mu=0.08$, $\sigma=0.30$, and $dt=0.25$, the deterministic log-return
component is

$$
(0.08-0.5(0.30)^2)(0.25)=(0.08-0.045)(0.25)=0.00875.
$$

If $dW=0.4$, the random component is $0.30(0.4)=0.12$, so the total log change
is $0.12875$.

## 6. Pitfalls

The arithmetic return drift $\mu$ is not the log-return drift. Dropping the
$-\sigma^2/2$ term produces a systematic error.

## 7. Code bridge

The exact GBM simulator in `quantxyz.stochastic` uses this correction explicitly.
