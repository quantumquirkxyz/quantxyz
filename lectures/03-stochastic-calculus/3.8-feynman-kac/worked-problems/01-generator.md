# Worked problem: generator of an OU process

For the OU SDE $dX_t=\kappa(\theta-X_t)dt+\sigma dW_t$, choose $f(x)=x^2$.
Then $f'(x)=2x$ and $f''(x)=2$. The generator is

$$
\mathcal Lf(x)=\kappa(\theta-x)(2x)+\frac12\sigma^2(2)
=2\kappa x(\theta-x)+\sigma^2.
$$

With $\kappa=0.5$, $\theta=2$, $\sigma=0.3$, and $x=1$:

$$
2(0.5)(1)(2-1)+0.3^2=1+0.09=1.09.
$$

Thus the instantaneous expected change in $X_t^2$ at this state is $1.09$ under
the stated model.
