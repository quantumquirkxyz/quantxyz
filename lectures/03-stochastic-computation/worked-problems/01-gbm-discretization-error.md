# Worked problem: one GBM discretization step

## Assumptions

The parameters $\mu$ and $\sigma$ are constant over the single step,
$Z\sim N(0,1)$, and $\Delta t$ is measured in years. This is a numerical
illustration under a geometric Brownian-motion model, not an empirical claim.

For (S_t=100), (mu=0.05), (sigma=0.20), (Delta t=1/252), and (Z=0.5), Euler--Maruyama gives

$$
\Delta S=\mu S_t\Delta t+\sigma S_t\sqrt{\Delta t}Z,
$$

so compute the drift term, compute the diffusion term, add them, and obtain (S_{t+\Delta t}^{Euler}=S_t+\Delta S). Compare the result with the exact GBM update and the Milstein update in the notebook. The comparison is a numerical-method experiment, not a forecast of an asset price.
