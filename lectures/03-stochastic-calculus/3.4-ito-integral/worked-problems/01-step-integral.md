# Worked problem: a two-step Itô integral

Take $t_0=0$, $t_1=0.5$, $t_2=1$, coefficients $H_0=1$ and $H_1=2$, and
increments $\Delta W_0=0.4$, $\Delta W_1=-0.1$. The step-process integral is

$$
I=H_0\Delta W_0+H_1\Delta W_1
=1(0.4)+2(-0.1)=0.4-0.2=0.2.
$$

The deterministic isometry target is

$$
\mathbb E[I^2]=\int_0^1H_t^2dt
=1^2(0.5)+2^2(0.5)=0.5+2=2.5.
$$

The single realized value $I=0.2$ is not expected to equal the population
second moment $2.5$.
