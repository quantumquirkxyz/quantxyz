# Worked problem: mean and dispersion

## Intuition and assumptions

The mean describes the center of a finite set of observations. Dispersion
describes how far observations move around that center. We will compute the
population variance, so the denominator is the number of observed values
$n$, not $n-1$. A sample-variance estimate would require the latter
denominator and represents a different convention.

## Complete calculation

For observations $x=(1,3,5,7)$, there are $n=4$ values. The mean is

$$
\bar{x}=\frac{1+3+5+7}{4}=\frac{16}{4}=4.
$$

Subtract the mean from every observation:

$$
(1-4,3-4,5-4,7-4)=(-3,-1,1,3).
$$

Square each deviation and add:

$$
(-3)^2+(-1)^2+1^2+3^2=9+1+1+9=20.
$$

The population variance and standard deviation are therefore

$$
\sigma^2=\frac{20}{4}=5,
\qquad
\sigma=\sqrt{5}=2.2360679.
$$

If these were a sample from a larger population, the unbiased sample-variance
convention would divide the same sum by $n-1=3$, producing $20/3$ instead.

## Python parity check

```python
import math

values = [1.0, 3.0, 5.0, 7.0]
mean = sum(values) / len(values)
variance = sum((value - mean) ** 2 for value in values) / len(values)
assert math.isclose(mean, 4.0, abs_tol=1e-12)
assert math.isclose(variance, 5.0, abs_tol=1e-12)
assert math.isclose(math.sqrt(variance), math.sqrt(5.0), abs_tol=1e-12)
```
