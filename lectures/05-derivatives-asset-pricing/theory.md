# Derivatives and Asset Pricing — Lecture Notes

These notes derive the Black–Scholes–Merton (BSM) model before using it. $S_t$
is spot, $K$ strike, $T$ time to maturity, $r$ the continuously compounded
rate, $q$ a continuous dividend yield, and $\sigma$ volatility per
square-root year. Prices are per option unit.

## 1. Payoffs, discounting, and bounds

$$C_T=(S_T-K)^+=\max(S_T-K,0),\qquad P_T=(K-S_T)^+=\max(K-S_T,0).$$

A dollar at $T$ has value $D(0,T)=e^{-rT}$. For $X_T=12$, $r=0.05$, and
$T=2$:

$$D(0,2)=e^{-0.05\times2}=e^{-0.10}=0.9048374180,$$
$$PV(X_T)=12(0.9048374180)=10.8580490161.$$

With dividends, necessary European bounds are

$$\max(S_0e^{-qT}-Ke^{-rT},0)\le C_0\le S_0e^{-qT},$$
$$\max(Ke^{-rT}-S_0e^{-qT},0)\le P_0\le Ke^{-rT}.$$

They are model bounds, not a promise that a trade is executable after costs.

## 2. Itô expansion and replication

Assume a frictionless market, continuous trading, constant $r,q,\sigma>0$,
continuous paths, European exercise, and the integrability required for the
stochastic integrals. Under the physical measure,

$$dS_t=\mu S_tdt+\sigma S_tdW_t^{\mathbb P}.$$

For $V(t,S)$, Itô's lemma and $(dW_t^{\mathbb P})^2=dt$ give

$$dV=\left(V_t+\mu SV_S+\tfrac12\sigma^2S^2V_{SS}\right)dt
 +\sigma SV_SdW_t^{\mathbb P}.$$

Short one option and hold $\Delta_t$ shares:

$$\Pi_t=-V(t,S_t)+\Delta_tS_t.$$

Set $\Delta_t=V_S(t,S_t)$. Then the two diffusion terms cancel term by term:

$$\begin{aligned}
d\Pi_t&=-dV+V_SdS\\
&=\left[-V_t-\mu SV_S-\tfrac12\sigma^2S^2V_{SS}+\mu SV_S\right]dt\\
&=\left(-V_t-\tfrac12\sigma^2S^2V_{SS}\right)dt.
\end{aligned}$$

The portfolio is locally riskless, so $d\Pi_t=r\Pi_tdt=r(-V+SV_S)dt$.
Moving all terms to the left gives the PDE

With a continuous dividend yield, the stock position also receives
$qS_tdt$. Thus

$$d\Pi_t=-dV+V_S(dS_t+qS_tdt),$$

and the riskless drift is
$-V_t-\tfrac12\sigma^2S^2V_{SS}+qSV_S$. Equating it to
$r\Pi_t=r(-V+SV_S)$ gives the dividend-adjusted PDE

$$\boxed{V_t+\tfrac12\sigma^2S^2V_{SS}+(r-q)SV_S-rV=0.}$$

The terminal conditions are $V(T,S)=(S-K)^+$ for a call and
$V(T,S)=(K-S)^+$ for a put. The unknown physical drift $\mu$ has disappeared.

## 3. Risk-neutral expectation and closed form

Girsanov's theorem changes to a pricing measure $\mathbb Q$ under which

$$dS_t=(r-q)S_tdt+\sigma S_tdW_t^{\mathbb Q}.$$

Integrating this geometric diffusion gives

$$S_T=S_0\exp\left((r-q-\tfrac12\sigma^2)T+\sigma\sqrt{T}Z\right),
\qquad Z\sim N(0,1).$$

Thus $V_0=e^{-rT}\mathbb E^{\mathbb Q}[\mathrm{payoff}(S_T)]$. Define

$$d_1=\frac{\ln(S_0/K)+(r-q+\tfrac12\sigma^2)T}{\sigma\sqrt{T}},
\qquad d_2=d_1-\sigma\sqrt{T}.$$ 

The event $S_T>K$ is equivalent to $Z>-d_2$. Completing the square in the
lognormal integral yields

$$\mathbb E^{\mathbb Q}[S_T\mathbf1_{\{S_T>K\}}]
=S_0e^{(r-q)T}N(d_1),\qquad
\mathbb Q(S_T>K)=N(d_2).$$

Substitution into the discounted payoff gives

$$\boxed{C_0=S_0e^{-qT}N(d_1)-Ke^{-rT}N(d_2)},$$
$$\boxed{P_0=Ke^{-rT}N(-d_2)-S_0e^{-qT}N(-d_1)}.$$

## 4. Complete numerical example

Take $S_0=K=100$, $r=0.05$, $q=0$, $\sigma=0.20$, $T=1$:

$$\ln(S_0/K)=0,\quad \tfrac12\sigma^2=0.020000,$$
$$\text{numerator}=0+(0.05+0.020000)(1)=0.070000,$$
$$\text{denominator}=0.20\sqrt1=0.200000,$$
$$d_1=0.070000/0.200000=0.350000,\qquad d_2=0.350000-0.200000=0.150000.$$

Numerically, $N(d_1)\approx0.636831$ and $N(d_2)\approx0.559618$; the
call value rounds to $C_0\approx10.450584$; the
full-precision values used below are

$$N(d_1)=0.6368306512,\quad N(d_2)=0.5596176924,
\quad e^{-rT}=e^{-0.05}=0.9512294245.$$

Therefore

$$\begin{aligned}
C_0&=100(0.6368306512)-100(0.9512294245)(0.5596176924)\\
&=63.68306512-53.23248155=10.45058357,
\end{aligned}$$

and

$$\begin{aligned}
P_0&=100(0.951229424500714)(0.440382307629758)
    -100(0.363169348824381)\\
&=41.890460904695-36.316934882438=5.573526022257.
\end{aligned}$$

Parity is exact up to displayed rounding:

$$C_0-P_0=10.450583572186-5.573526022257=4.877057549929,$$
$$S_0-Ke^{-rT}=100-100(0.9512294245)=4.87705755.$$

## 5. Greeks and numerical differentiation

For a call with $q=0$,

$$\Delta=N(d_1),\quad \Gamma=\frac{\phi(d_1)}{S_0\sigma\sqrt{T}},
\quad \mathrm{Vega}=S_0\phi(d_1)\sqrt{T},$$
$$\Theta=-\frac{S_0\phi(d_1)\sigma}{2\sqrt{T}}-rKe^{-rT}N(d_2),
\quad \rho=KTe^{-rT}N(d_2).$$

With $\phi(0.35)=0.3752403469$ this gives

$$\Delta=0.6368306512,\quad \Gamma=0.0187620173,
\quad \mathrm{Vega}=37.52403469,$$
$$\Theta=-6.41402755,\qquad \rho=53.23248155.$$

Desk theta is the calendar-time derivative $dV/dt$. Since $T$ is time
remaining, it is the negative of $dV/dT$; this sign convention is also used by
the companion implementation and finite-difference check.

Central finite differences make the approximation explicit:

$$\Delta_h=\frac{V(S+h)-V(S-h)}{2h},\qquad
\Gamma_h=\frac{V(S+h)-2V(S)+V(S-h)}{h^2}.$$

The volatility, maturity, and rate bumps are analogous. Large bumps cause
truncation error; tiny bumps cause floating-point cancellation. The notebook
compares all five finite-difference estimates to the closed forms.

## 6. Implied volatility, calibration, and hedging

Implied volatility solves

$$f(\sigma)=V_{\mathrm{BS}}(\sigma)-V_{\mathrm{mkt}}=0.$$

Since vega is positive for $T>0,\sigma>0$, bisection is valid after checking
the no-arbitrage price bounds. At each iteration,

$$\sigma_M=\frac{\sigma_L+\sigma_U}{2}.$$

If $f(\sigma_M)<0$, replace $\sigma_L$ by $\sigma_M$; otherwise replace
$\sigma_U$ by $\sigma_M$. Stop on a stated residual or interval tolerance.
Invalid quotes are rejected, not silently fitted. A log-linear discount curve
interpolates $\ln D(0,T)$, preserving positive discount factors; a volatility
grid is only a finite-domain diagnostic, not a proof of global arbitrage-freedom.

### Newton--Raphson derivation and worked iterations

Linearizing the residual around $\sigma_n$ gives

$$f(\sigma_{n+1})\approx f(\sigma_n)+f'(\sigma_n)(\sigma_{n+1}-\sigma_n)=0.$$

Because $f'(\sigma)=\partial V_{\mathrm{BS}}/\partial\sigma=\mathrm{Vega}(\sigma)$,

$$\boxed{\sigma_{n+1}=\sigma_n-
\frac{V_{\mathrm{BS}}(\sigma_n)-V_{\mathrm{mkt}}}
{S_0e^{-qT}\phi(d_1(\sigma_n))\sqrt{T}}}.$$

For the synthetic call above, $V_{\mathrm{mkt}}=10.4505835722$ and
$\sigma_0=0.30$. Each row is recomputed from the preceding row:

| $n$ | $\sigma_n$ | $V_{\mathrm{BS}}(\sigma_n)$ | $f(\sigma_n)$ | Vega | $\sigma_{n+1}$ |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.3000000000 | 14.2312547860 | 3.7806712138 | 37.9432933117 | 0.2003599613 |
| 1 | 0.2003599613 | 10.4640914094 | 0.0135078372 | 37.5275685223 | 0.2000000169 |
| 2 | 0.2000000169 | 10.4505842074 | 0.0000006353 | 37.5240348584 | 0.2000000000 |
| 3 | 0.2000000000 | 10.4505835722 | 0.0000000000 | 37.5240346917 | — |

The implementation checks the price bracket, maintains a volatility bracket,
and falls back to the midpoint if a Newton step leaves that bracket. This
safeguard is important when vega is small; fast Newton convergence is not a
guarantee for arbitrary or invalid quotes.

For one-step delta hedging of a short option, $B_t=C_t-\Delta_tS_t$ and

$$\Pi_{t+\Delta t}=B_te^{r\Delta t}+\Delta_tS_{t+\Delta t}-C_{t+\Delta t}.$$

Residual P&L contains gamma, volatility mismatch, jumps, rebalancing and costs.
BSM is a conditional model, not evidence of a live trading edge.

## Competence checks and boundary

Reproduce the numerical example, explain why $\mu$ cancels, compute the call
lower bound for $S_0=105,K=100,r=0.03,q=0.01,T=2$, and state the units of every
Greek bump. All values are synthetic and cross-checked by the companion
notebook against src/quantxyz; they are not market quotes.
