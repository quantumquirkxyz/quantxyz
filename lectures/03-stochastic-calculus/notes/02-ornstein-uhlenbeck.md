# Ornstein–Uhlenbeck dynamics

## 1. Intuition and quantitative-finance purpose

An Ornstein–Uhlenbeck (OU) process is a continuous-time model that is pulled
toward a long-run level. The pull is useful for teaching short-rate models,
spread trading, and mean-reverting state variables. It is a model assumption,
not evidence that a traded spread must revert in the future.

## 2. Prerequisites and assumptions

Study mean reversion under the synthetic SDE

$$
dX_t=\kappa(\theta-X_t)dt+\sigma dW_t,
$$

where $\kappa>0$, $\sigma>0$, and $W_t$ is standard Brownian motion. The
coefficients are constant, the Brownian increments are independent, and the
initial value $X_0$ is fixed. The process is Gaussian because the solution is a
constant plus a linear stochastic integral.

## 3. Exact solution and notation

Rewrite the SDE as

$$
dX_t+\kappa X_tdt=\kappa\theta dt+\sigma dW_t.
$$

Multiplying by $e^{\kappa t}$ and applying the product rule gives

$$
d\left(e^{\kappa t}X_t\right)=\kappa\theta e^{\kappa t}dt+\sigma e^{\kappa t}dW_t.
$$

Integrating from $0$ to $t$ and multiplying by $e^{-\kappa t}$ yields

$$
X_t=\theta+(X_0-\theta)e^{-\kappa t}
+\sigma\int_0^t e^{-\kappa(t-s)}dW_s.
$$

The stochastic integral has zero mean. By Itô isometry,

$$
\begin{aligned}
\operatorname{Var}(X_t\mid X_0)
&=\sigma^2\int_0^t e^{-2\kappa(t-s)}ds\\
&=\sigma^2\left[\frac{e^{-2\kappa(t-s)}}{2\kappa}\right]_{s=0}^{s=t}\\
&=\frac{\sigma^2}{2\kappa}\left(1-e^{-2\kappa t}\right).
\end{aligned}
$$

Thus

$$
X_t\mid X_0\sim N\left(\theta+(X_0-\theta)e^{-\kappa t},
\frac{\sigma^2}{2\kappa}(1-e^{-2\kappa t})\right).
$$

## 4. Complete numerical example

For $X_0=1$, $\theta=2$, $\kappa=0.5$, $\sigma=0.3$, and $t=2$:

$$
\kappa t=0.5\times2=1,
\qquad e^{-\kappa t}=e^{-1}=0.3678794412.
$$

The conditional mean is

$$
\mathbb E[X_2\mid X_0=1]
=2+(1-2)(0.3678794412)
=2-0.3678794412
=1.6321205588.
$$

The variance is

$$
\frac{0.3^2}{2(0.5)}(1-e^{-2})
=\frac{0.09}{1}(1-0.1353352832)
=0.09(0.8646647168)
=0.0778198245.
$$

The conditional standard deviation is

$$
\sqrt{0.0778198245}=0.2789618667.
$$

Therefore

$$
X_2\mid X_0=1\sim N(1.6321205588,0.0778198245).
$$

## 5. Pitfalls and code bridge

The parameter $\kappa$ has units of inverse time; it is not a volatility. As
$t\to\infty$, the mean tends to $\theta$ and the variance tends to
$\sigma^2/(2\kappa)$. Use the exact transition when available rather than
treating Euler output as exact. A numerical experiment must state its time unit
and random seed.

## References

Uhlenbeck, G., and Ornstein, L. (1930). On the theory of the Brownian motion.
*Physical Review*, 36(5), 823–841.
