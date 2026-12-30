# Solved problem: one GARCH update

The previous innovation contributes $0.1(0.02)^2=0.00004$. The lagged variance
contributes $0.85(0.0004)=0.00034$. Adding the intercept gives

$$h_t=0.0001+0.00004+0.00034=0.00048,$$

and $\sqrt{h_t}=0.0219089023$. Since $0.1+0.85=0.95<1$, the recursion is
covariance-stationary under the stated assumptions.
