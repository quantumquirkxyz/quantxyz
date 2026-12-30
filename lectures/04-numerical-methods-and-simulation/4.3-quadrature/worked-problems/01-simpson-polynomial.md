# Worked problem: Simpson's exactness for a cubic

For $f(x)=x^3$ on $[0,1]$ with two intervals, $h=0.5$ and the grid values are
$f(0)=0$, $f(0.5)=0.125$, and $f(1)=1$. Simpson gives

$$
S_h=\frac{0.5}{3}[0+4(0.125)+1]
=\frac{0.5}{3}(1.5)=0.25.
$$

The exact result is

$$
\int_0^1x^3dx=\left[\frac{x^4}{4}\right]_0^1=0.25.
$$

The error is exactly zero because Simpson's rule integrates cubic polynomials
exactly in exact arithmetic.
