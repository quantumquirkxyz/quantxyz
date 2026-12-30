# Monte Carlo Error and Confidence Intervals

## Intuition and assumptions

Monte Carlo replaces an expectation by an average of independent draws. Let
$Y_1,\ldots,Y_M$ be identically distributed with finite variance $\tau^2$.
Then $\bar Y$ is unbiased for $\mathbb{E}[Y]$ and has standard error
$\tau/\sqrt{M}$. Independence and finite variance are assumptions to check,
not automatic properties of a simulator.

## Calculation

For sample standard deviation $s=2.00$ and $M=10{,}000$,

$$
\operatorname{SE}(\bar Y)=\frac{s}{\sqrt{M}}
=\frac{2.00}{100}=0.0200.
$$

A normal approximation with multiplier $1.96$ gives a 95% interval half-width

$$
1.96(0.0200)=0.0392.
$$

Thus an estimate $\bar Y=5.10$ is reported as approximately
$[5.0608,5.1392]$, subject to the normal approximation and sampling assumptions.

## Failure modes

More paths reduce sampling error at rate $M^{-1/2}$, not linearly. Dependence,
heavy tails, poor random-number streams, and model bias are not fixed by adding
paths. The code reports both the estimate and standard error.
