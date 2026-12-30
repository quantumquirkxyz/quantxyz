# Convexity and KKT conditions

## Objective

Use gradients, Hessians, and Karush–Kuhn–Tucker conditions to solve a small
constrained allocation problem and distinguish a sufficient condition from a
numerical heuristic.

## Assumptions

The objective is convex, the equality constraint is affine, and the feasible
set is non-empty. For the numerical example, all quantities are synthetic.

## Worked derivation

Minimize

$$f(w_1,w_2)=\frac12(w_1^2+2w_2^2)$$

subject to $w_1+w_2=1$ and $w_1,w_2\ge0$. The Lagrangian is

$$\mathcal L=\frac12w_1^2+w_2^2+\lambda(w_1+w_2-1)-\mu_1w_1-\mu_2w_2.$$

Stationarity gives $w_1+\lambda-\mu_1=0$ and $2w_2+\lambda-mu_2=0$.
At the interior solution, $mu_1=mu_2=0$, so $w_1=-\lambda$ and
$w_2=-\lambda/2$. Substitution into $w_1+w_2=1$ gives
$-\frac32\lambda=1$, hence $\lambda=-\frac23$,
$w_1=\frac23$, and $w_2=\frac13$. The Hessian is

$$H=\begin{pmatrix}1&0\\0&2\end{pmatrix},$$

which is positive definite, so the convex KKT point is the global minimizer.
The objective value is
$f(2/3,1/3)=\frac12(4/9)+1/9=1/3$.

## Limitations

Convexity does not hold for every portfolio objective. Transaction costs,
integer constraints, and non-convex derivatives require different analysis.

## References

Boyd, S., and Vandenberghe, L. (2004). *Convex Optimization*. Cambridge University Press.
