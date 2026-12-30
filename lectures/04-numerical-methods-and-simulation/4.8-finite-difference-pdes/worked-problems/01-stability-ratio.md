# Worked problem: explicit heat stability

For $\alpha=0.5$, $\Delta x=0.2$, and $\Delta t=0.01$,

$$
\lambda=\frac{0.5(0.01)}{0.2^2}=\frac{0.005}{0.04}=0.125.
$$

Because $0.125\leq0.5$, the standard explicit stability restriction is
satisfied. If the time step were $0.05$, then
$\lambda=0.5(0.05)/0.04=0.625$, violating the restriction and requiring a
smaller time step or an implicit scheme.
