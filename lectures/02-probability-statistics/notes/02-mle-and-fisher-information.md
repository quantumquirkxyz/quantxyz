# Maximum likelihood and Fisher information

## Objective

Derive the Gaussian mean maximum-likelihood estimator and compute its observed
curvature and standard error without treating an estimator as a true parameter.

## Assumptions

$X_1,\ldots,X_n$ are independent observations from $N(\mu,\sigma^2)$ with
known $\sigma^2>0$. The observations below are synthetic.

## Derivation

The log likelihood is

$$\ell(\mu)=-\frac n2\ln(2\pi\sigma^2)-\frac{1}{2\sigma^2}\sum_{i=1}^n(X_i-\mu)^2.$$

Differentiate term by term:

$$\frac{\partial\ell}{\partial\mu}
=\frac{1}{\sigma^2}\sum_{i=1}^n(X_i-\mu).$$

Set the score to zero: $\sum_iX_i-n\hat\mu=0$, hence
$\hat\mu=\bar X$. The second derivative is $-n/\sigma^2<0$, so this stationary
point is the unique maximum. For observations $(1,2,4)$,
$\hat\mu=(1+2+4)/3=7/3\approx2.333333$. With $\sigma=2$,
$\mathcal I(\mu)=n/\sigma^2=3/4$ and the asymptotic standard error is
$1/\sqrt{\mathcal I}=2/\sqrt3\approx1.154701$.

## References

Casella, G., and Berger, R. (2002). *Statistical Inference*. Duxbury.
