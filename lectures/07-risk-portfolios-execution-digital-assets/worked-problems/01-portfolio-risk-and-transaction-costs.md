# Worked problem: portfolio risk and transaction cost

## Assumptions

The covariance matrix describes one return horizon, weights are fully invested
and dimensionless, notional is measured in currency units, and 20 basis points
means $20/10{,}000=0.002$ of notional.

For weights (w=(0.5,0.5)^	op) and covariance matrix

$$
\Sigma=\begin{bmatrix}0.04&0.01\\0.01&0.09\end{bmatrix},
$$

compute $\Sigma w=(0.025,0.05)^\top$, then
$w^\top\Sigma w=0.5(0.025)+0.5(0.05)=0.0375$, and volatility
$\sqrt{0.0375}\approx0.1936$. If notional is (10{,}000) and round-trip cost is 20 basis points, cost is
$10{,}000\times0.002=20$. Keep variance units and currency cost units separate.
