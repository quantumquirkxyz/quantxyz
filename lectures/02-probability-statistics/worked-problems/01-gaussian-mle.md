# Solved problem: Gaussian mean MLE

## Assumptions

The observations are independent Gaussian draws and the variance is known.

For $x=(1,2,4)$, calculate the mean estimator explicitly:

$$\hat\mu=\frac{1+2+4}{3}=\frac73=2.3333333333.$$

With known $\sigma=2$, the information is
$\mathcal I=3/2^2=0.75$. The information-based standard error is

$$\operatorname{se}(\hat\mu)=\frac1{\sqrt{0.75}}=1.1547005384.$$

The calculation quantifies sampling uncertainty; it does not establish that
the Gaussian model is correct.
