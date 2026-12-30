# GARCH(1,1) volatility recursion

## Assumptions

Returns are conditionally zero mean and the variance follows
$h_t=\omega+\alpha\epsilon_{t-1}^2+\beta h_{t-1}$, with
$\omega>0$, $\alpha,\beta\ge0$, and $\alpha+\beta<1$ for covariance stationarity.

Suppose $\omega=0.0001$, $\alpha=0.1$, $\beta=0.85$, $h_{t-1}=0.0004$, and
$\epsilon_{t-1}=0.02$. First, $\epsilon_{t-1}^2=0.0004$. Then

$$h_t=0.0001+0.1(0.0004)+0.85(0.0004)
=0.0001+0.00004+0.00034=0.00048.$$

The conditional volatility is $\sqrt{0.00048}=0.0219089$. The long-run variance
is $\omega/(1-\alpha-\beta)=0.0001/0.05=0.002$, under this parameterization.

## References

Bollerslev, T. (1986). Generalized autoregressive conditional heteroskedasticity.
*Journal of Econometrics*, 31(3), 307–327.
