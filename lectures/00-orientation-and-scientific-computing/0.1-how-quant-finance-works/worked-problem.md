# Worked problem: price a deterministic payoff

Given $X_T=125$, $T=2$, and $r=0.04$, compute $V_0$. First compute the
discount factor $e^{-rT}=e^{-0.08}=0.9231163464$. Multiply by the payoff:
$V_0=125(0.9231163464)=115.3895433$. Python parity is
`assert abs(125*exp(-.08)-115.3895433)<1e-7`.
