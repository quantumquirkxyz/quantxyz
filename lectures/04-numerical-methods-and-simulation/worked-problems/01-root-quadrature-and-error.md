# Worked Problem: Root Finding, Quadrature, and Error

## Problem

Find the positive root of $x^2-2=0$ using Newton's method from $x_0=1.5$ and
approximate $\int_0^1x^4dx$ with composite Simpson's rule using 10 intervals.

## Solution

The derivative is $f'(x)=2x$. The first update is

$$
x_1=1.5-\frac{1.5^2-2}{2(1.5)}
=1.5-\frac{0.25}{3}=1.4166666667.
$$

The second update is

$$
x_2=1.4166666667-\frac{1.4166666667^2-2}{2(1.4166666667)}
=1.4142156863.
$$

Continuing gives $x=1.4142135624$, whose residual is below $10^{-12}$.

The analytic integral is

$$
\int_0^1x^4dx=\left[\frac{x^5}{5}\right]_0^1=\frac{1}{5}=0.2.
$$

Composite Simpson's rule with $h=(1-0)/10=0.1$ is

$$
I_{S}=\frac{h}{3}\left[f(x_0)+f(x_{10})+4\sum_{j\ \mathrm{odd}}f(x_j)+2\sum_{j\ \mathrm{even},\,0<j<10}f(x_j)\right].
$$

Evaluating $f(x)=x^4$ on the grid gives $I_S=0.2000133333$, so the absolute
error is $|0.2000133333-0.2|=0.0000133333$. The test suite independently
recomputes this value through `composite_simpson`.
