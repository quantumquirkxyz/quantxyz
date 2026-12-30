# Solved problem: OU conditional moments

## Assumptions

The OU coefficients are constant and the Brownian process has independent
Gaussian increments.

Use $\mathbb E[X_t]=\theta+(X_0-\theta)e^{-\kappa t}$ with
$(X_0,\theta,\kappa,t)=(1,2,0.5,2)$. First, $\kappa t=1$ and
$e^{-1}=0.3678794412$. Therefore

$$\mathbb E[X_t]=2+(1-2)(0.3678794412)=1.6321205588.$$

For $\sigma=0.3$, the variance is

$$\frac{0.3^2}{2(0.5)}(1-e^{-2})
=0.09(1-0.1353352832)=0.0778198245.$$

The standard deviation is $\sqrt{0.0778198245}=0.278962$. This is a conditional
distribution calculation, not an estimate from market observations.
