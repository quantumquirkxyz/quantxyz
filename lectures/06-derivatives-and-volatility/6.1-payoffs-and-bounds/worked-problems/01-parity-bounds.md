# Worked problem — parity and bounds

Let $S_0=100$, $K=105$, $r=0.04$, $T=0.5$. Compute
$D=e^{-0.04(0.5)}=e^{-0.02}=0.9801986733$. Then $KD=105(0.9801986733)
=102.9208606965$. The call lower bound is
$\max(100-102.9208606965,0)=0$; the put upper bound is $102.9208606965$.
Parity is $C_0-P_0=S_0-KD$ whenever the assumptions hold.
