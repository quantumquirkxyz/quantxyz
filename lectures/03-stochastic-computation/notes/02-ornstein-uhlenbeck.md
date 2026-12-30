# Ornstein–Uhlenbeck dynamics

## Objective and assumptions

Study mean reversion under the synthetic SDE
$dX_t=\kappa(\theta-X_t)dt+\sigma dW_t$, where $\kappa>0$ and $\sigma>0$.
The coefficients are constant and the Brownian increments are independent.

## Exact conditional mean and variance

Rewrite the SDE as $dX_t+\kappa X_tdt=\kappa\theta dt+\sigma dW_t$.
Multiplying by $e^{\kappa t}$ and applying the product rule gives

$$d(e^{\kappa t}X_t)=\kappa\theta e^{\kappa t}dt+sigma e^{\kappa t}dW_t.$$

Integrating from $0$ to $t$ and multiplying by $e^{-\kappa t}$ yields

$$X_t=\theta+(X_0-\theta)e^{-\kappa t}
+\sigma\int_0^t e^{-\kappa(t-s)}dW_s.$$

The stochastic integral has zero mean. By Itô isometry, its variance is

$$\sigma^2\int_0^t e^{-2\kappa(t-s)}ds
=\frac{\sigma^2}{2\kappa}(1-e^{-2\kappa t}).$$

For $X_0=1$, $\theta=2$, $\kappa=0.5$, $\sigma=0.3$, $t=2$,
$e^{-\kappa t}=e^{-1}=0.367879$, so the conditional mean is
$2-0.367879=1.632121$ and the variance is
$0.09(1-e^{-2})=0.077808$.

## References

Uhlenbeck, G., and Ornstein, L. (1930). On the theory of the Brownian motion.
*Physical Review*, 36(5), 823–841.
