# Worked problem: market price of risk

Suppose a synthetic asset has physical drift $\mu=0.10$, short rate $r=0.04$,
and volatility $\sigma=0.30$. The market price of risk is

$$
\lambda=\frac{\mu-r}{\sigma}=\frac{0.10-0.04}{0.30}
=\frac{0.06}{0.30}=0.20.
$$

Under the measure defined by this constant parameter, the adjusted drift is

$$
\mu-\sigma\lambda=0.10-0.30(0.20)=0.10-0.06=0.04.
$$

The equality is algebraic under the model assumptions; it is not an empirical
estimate of a risk premium.
