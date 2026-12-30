# Worked problem: one GBM discretization step

## Assumptions

The parameters $\mu$ and $\sigma$ are constant over the single step,
$Z\sim N(0,1)$, and $\Delta t$ is measured in years. This is a numerical
illustration under a geometric Brownian-motion model, not an empirical claim.

For $S_t=100$, $\mu=0.05$, $\sigma=0.20$, $\Delta t=1/252$, and $Z=0.5$,
Euler–Maruyama gives

$$
\Delta S=\mu S_t\Delta t+\sigma S_t\sqrt{\Delta t}Z.
$$

The drift contribution is

$$
\mu S_t\Delta t=0.05(100)\left(\frac{1}{252}\right)=0.0198412698.
$$

The diffusion contribution is

$$
\sigma S_t\sqrt{\Delta t}Z
=0.20(100)\sqrt{\frac{1}{252}}(0.5)
=0.6299407883.
$$

Therefore

$$
\Delta S=0.0198412698+0.6299407883=0.6497820581,
$$

and

$$
S_{t+\Delta t}^{\mathrm{Euler}}=100+0.6497820581=100.6497820581.
$$

The exact GBM and Milstein updates should be computed with the same shock and
compared in the notebook. This is a numerical-method experiment, not a
forecast of an asset price.
