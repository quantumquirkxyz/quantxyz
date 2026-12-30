# Worked problem: one Itô log step

Let $S_0=80$, $\mu=0.06$, $\sigma=0.25$, $\Delta t=0.5$, and
$\Delta W=0.3$. Applying the logarithmic Itô formula gives

$$
\Delta\ln S
=\left(0.06-\frac12(0.25)^2\right)(0.5)+0.25(0.3).
$$

Compute the correction: $\frac12(0.25)^2=0.03125$. The drift part is
$ (0.06-0.03125)(0.5)=0.014375$. The shock part is $0.075$. Therefore

$$
\Delta\ln S=0.014375+0.075=0.089375.
$$

The corresponding multiplicative factor is
$e^{0.089375}=1.0934924067$, so the transformed level is
$80(1.0934924067)=87.479392536$. This is a model calculation under one
specified shock.
