# 3.7 Girsanov and a change of measure

## 1. Intuition and purpose

Girsanov's theorem changes the probability measure so that a drift can be
removed or replaced while the diffusion remains Brownian under the new measure.
In pricing, this separates a physical drift assumption from a risk-neutral
pricing measure. It does not create a free profit or eliminate model risk.

## 2. Prerequisites and diagram

Assume Brownian motion, stochastic exponentials, and an integrability condition.

```mermaid
flowchart LR
    A[Physical measure P] --> B[Density process]
    B --> C[Equivalent measure Q]
    C --> D[Adjusted Brownian motion]
```

## 3. Formula and assumptions

For constant market price of risk $\lambda$ over horizon $T$, define

$$
Z_T=\exp\left(-\lambda W_T-\frac12\lambda^2T\right).
$$

When the stochastic exponential is a true martingale and $\mathbb E_P[Z_T]=1$,
set $dQ=Z_TdP$. Then $W_t^Q=W_t+\lambda t$ is Brownian under $Q$.

## 4. Drift transformation

Suppose under $P$,

$$
dS_t=\mu S_tdt+\sigma S_tdW_t.
$$

Since $dW_t=dW_t^Q-\lambda dt$,

$$
dS_t=(\mu-\sigma\lambda)S_tdt+\sigma S_tdW_t^Q.
$$

Choosing $\lambda=(\mu-r)/\sigma$ changes the drift to $r$.

## 5. Worked numbers

Take $\mu=0.08$, $r=0.03$, and $\sigma=0.20$. Then

$$
\lambda=\frac{0.08-0.03}{0.20}=\frac{0.05}{0.20}=0.25.
$$

The transformed drift is $0.08-0.20(0.25)=0.08-0.05=0.03=r$.

## 6. Pitfalls

The density must be normalized and integrable. A change of measure changes
probabilities, not realized paths; it also does not justify using a risk-neutral
model for forecasting physical returns.

## 7. Code bridge

Implement density diagnostics only with finite samples and report sampling error.
