# Worked problem: two root solvers

For $f(x)=x^2-2$, the bracket $[1,2]$ is valid because
$f(1)=-1$ and $f(2)=2$. The first bisection midpoint is $m_1=1.5$ with
$f(m_1)=0.25$, so the new bracket is $[1,1.5]$.

Newton from $x_0=1.5$ gives

$$
x_1=1.5-\frac{0.25}{3}=1.4166666667.
$$

The methods target the same root $\sqrt2=1.4142135624$ but have different
failure modes: bisection is slower but bracket-preserving; Newton can leave the
valid domain if the tangent is poorly scaled.
