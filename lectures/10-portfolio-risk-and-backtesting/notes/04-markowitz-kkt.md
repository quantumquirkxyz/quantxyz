# Markowitz allocation with a return constraint

## Assumptions

Expected returns and covariance are treated as fixed inputs, short selling is
allowed in the algebra, and the covariance matrix is positive definite.

Minimize $\frac12w^\top\Sigma w$ subject to $\mathbf1^\top w=1$ and
$\mu^\top w=r_*$. The Lagrangian is

$$\mathcal L=\frac12w^\top\Sigma w+\lambda(\mathbf1^\top w-1)
+\gamma(\mu^\top w-r_*).$$

Differentiating $w$ gives $\Sigma w+\lambda\mathbf1+\gamma\mu=0$, so

$$w=-\Sigma^{-1}(\lambda\mathbf1+\gamma\mu).$$

Substitute into the two constraints to obtain the $2\times2$ linear system

$$\begin{pmatrix}A&B\\B&C\end{pmatrix}
\begin{pmatrix}\lambda\\\gamma\end{pmatrix}
=-\begin{pmatrix}1\\r_*\end{pmatrix},$$

where $A=\mathbf1^\top\Sigma^{-1}\mathbf1$,
$B=\mathbf1^\top\Sigma^{-1}\mu$, and $C=\mu^\top\Sigma^{-1}\mu$.
This reduces the constrained problem to a transparent linear solve.

## References

Markowitz, H. (1952). Portfolio selection. *The Journal of Finance*, 7(1), 77–91.
