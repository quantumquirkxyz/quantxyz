# Worked problem — one-step hedge ledger

For any initial option value $C_0$ and delta $\Delta_0$, set
$B_0=C_0-\Delta_0S_0$. After $\Delta t$, the cash is
$B_0e^{r\Delta t}$, the stock is $\Delta_0S_1$, and the short option liability
is $-C_1$. Thus $\Pi_1=B_0e^{r\Delta t}+\Delta_0S_1-C_1$. Substituting the
exact BSM values in the notebook gives the residual without rounding each
intermediate ledger entry.
