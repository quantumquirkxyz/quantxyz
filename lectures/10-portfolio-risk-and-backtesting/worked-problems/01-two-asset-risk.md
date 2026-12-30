# Solved problem: two-asset portfolio volatility

## Assumptions

Returns share a common period, weights are fixed, and the covariance matrix is
treated as known for this calculation.

For weights $(0.6,0.4)$, volatilities $(0.1,0.2)$, and correlation $0.25$,

$$\Sigma=\begin{pmatrix}0.01&0.005\\0.005&0.04\end{pmatrix}.$$

First compute $\Sigma w=(0.008,0.019)^\top$. Then

$$\sigma_p^2=(0.6)(0.008)+(0.4)(0.019)=0.0124,$$

so $\sigma_p=\sqrt{0.0124}=0.1113552873$ per period.
