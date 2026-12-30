# Worked problem: conditioning and portfolio variance

## Assumptions

The covariance matrix is symmetric, the weights are dimensionless portfolio
fractions, and the entries of $\Sigma$ are variance units for one common
return horizon.

Let (w=(0.6,0.4)^	op) and
[

\Sigma=\begin{bmatrix}0.04&0.012\\0.012&0.09\end{bmatrix}.

]

1. Compute $\Sigma w=(0.04\cdot0.6+0.012\cdot0.4,\;0.012\cdot0.6+0.09\cdot0.4)^	op=(0.0288,0.0432)^	op$.
2. Compute $w^\top\Sigma w=0.6(0.0288)+0.4(0.0432)=0.03456$.
3. The portfolio volatility is $\sqrt{0.03456}\approx0.1859$, or 18.59% in the stated return units.

Reproduce the matrix operations and conditioning discussion in the [linear-algebra note](../notes/01-linear-algebra-and-conditioning.md) and notebook.
