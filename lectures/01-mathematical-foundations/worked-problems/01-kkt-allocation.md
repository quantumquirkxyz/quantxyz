# Solved problem: two-variable KKT allocation

Given $f(w)=\frac12w_1^2+w_2^2$ and $w_1+w_2=1$, derive the stationary
conditions, solve for $\lambda$, compute $(w_1,w_2)$, and verify the objective.

$$\frac{\partial\mathcal L}{\partial w_1}=w_1+\lambda=0,
\qquad \frac{\partial\mathcal L}{\partial w_2}=2w_2+\lambda=0.$$

Therefore $w_1=-\lambda$ and $w_2=-\lambda/2$. The constraint becomes
$-\lambda-\lambda/2=1$, so $\lambda=-2/3$. Thus
$w_1=2/3$, $w_2=1/3$, and

$$f(w)=\frac12\left(\frac23\right)^2+\left(\frac13\right)^2
=\frac29+\frac19=\frac13.$$

The Hessian diagonal $(1,2)$ is positive, proving global optimality under the
stated convexity assumptions.
