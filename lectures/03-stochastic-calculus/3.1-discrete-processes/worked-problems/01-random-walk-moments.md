# Worked problem: five-step random walk

Assume independent increments $X_i\in\{-1,+1\}$ with $p=0.6$ and $S_0=10$.

The increment mean is

$$
\mathbb E[X_i]=(1)(0.6)+(-1)(0.4)=0.2.
$$

Therefore

$$
\mathbb E[S_5]=10+5(0.2)=11.
$$

Since $X_i^2=1$, the increment variance is

$$
\operatorname{Var}(X_i)=1-(0.2)^2=0.96.
$$

Independence gives $\operatorname{Var}(S_5)=5(0.96)=4.8$ and standard deviation
$\sqrt{4.8}=2.1908902300$. This describes a model distribution, not a market
forecast.
