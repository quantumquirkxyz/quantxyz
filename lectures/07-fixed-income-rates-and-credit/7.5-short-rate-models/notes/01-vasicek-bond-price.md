# 7.5 Vasicek short-rate model

## Intuition and definition

The Vasicek process pulls the short rate toward a long-run level while adding
Gaussian shocks:

$$dr_t=\kappa(\theta-r_t)dt+\sigma dW_t.$$

Its conditional mean is $\mathbb{E}[r_T\mid r_0]=\theta+(r_0-\theta)e^{-\kappa T}$.

## Complete numbers

Take $r_0=0.03$, $\theta=0.05$, $\kappa=0.5$, and $T=2$. Since $e^{-1}=0.36787944$,

$$\mathbb{E}[r_2]=0.05+(0.03-0.05)(0.36787944)=0.0426424112.$$

The mean moves toward $5\%$ but does not reach it in finite time. With
$\sigma=0.01$, the model's analytic bond-price function is available in the
library; it is not a market quote.

## Python parity check

```python
from quantxyz.curves.short_rate import vasicek_mean

assert abs(vasicek_mean(2.0, 0.03, 0.5, 0.05) - 0.0426424112) < 1e-10
```

## Limitations

Gaussian rates can become negative and constant parameters may fit poorly.
Calibration and stress testing are required before use.
