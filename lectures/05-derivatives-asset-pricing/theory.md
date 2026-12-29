# Derivatives and Asset Pricing — Theory Notes

## 1. Payoffs and discounting

A European call and put have terminal payoffs

$$C_T=max(S_T-K,0), \qquad P_T=max(K-S_T,0).$$

With continuously compounded rate r, a deterministic cash flow XT at time T has present value

$$PV(X_T)=e^{-rT}X_T.$$

For XT=12, r=0.05, T=2: PV=12e^(-0.1), approximately 10.858.

## 2. Black–Scholes model

Under the risk-neutral model,

$$dS_t=rS_tdt+\sigma S_tdW_t.$$

This is a pricing model under assumptions: frictionless trading, constant rate, constant volatility, continuous paths, no arbitrage, European exercise, and specified dividend/carry convention.

Define

$$d_1={ln(S_0/K)+(r+\frac12\sigma^2)T\over \sigma\sqrt T}, \qquad d_2=d_1-\sigma\sqrt T.$$

Then

$$C_0=S_0N(d_1)-Ke^{-rT}N(d_2),$$
$$P_0=Ke^{-rT}N(-d_2)-S_0N(-d_1).$$

For S0=K=100, r=0.05, sigma=0.20, T=1:

1. ln(S0/K)=0.
2. 0.5 sigma squared=0.5(0.2)^2=0.02.
3. Numerator d1=0+0.05+0.02=0.07.
4. Denominator=0.2 times sqrt(1)=0.2.
5. d1=0.07/0.2=0.35.
6. d2=0.35-0.2=0.15.
7. Evaluate N(d1), N(d2), then substitute.

## 3. Put–call parity

Because call minus put equals ST-K at maturity,

$$C_0-P_0=S_0-Ke^{-rT}.$$

A numerical violation can reflect inconsistent inputs or conventions. It is not automatically a realizable arbitrage after costs, liquidity, and constraints.

## 4. Implied volatility

Given observed call price Cobs, solve

$$f(\sigma)=CBS(\sigma)-Cobs=0.$$

Bisection requires a bracket [sigmaL,sigmaU] with opposite signs. At each iteration compute sigmaM=(sigmaL+sigmaU)/2, evaluate f, retain the half-interval containing the sign change, and stop when residual or interval width meets tolerance.

## 5. Greeks

Greeks are local derivatives:

$$Delta=\partial C/\partial S, \quad Gamma=\partial^2C/\partial S^2, \quad Vega=\partial C/\partial\sigma.$$

Central finite differences use

$$Delta_happrox[C(S+h)-C(S-h)]/(2h).$$

Large h creates truncation error; very small h creates cancellation. Inspect several h values.

## 6. Discrete hedging

At t, hold Ht=Delta_t shares and cash Bt=Ct-HtSt. At the next date, revalue both positions. The residual reflects curvature, volatility mismatch, rebalancing interval, jumps, and costs. Continuous replication is an ideal limit, not the same as discrete trading.

## Research boundary

The synthetic notebook validates algebra and implementation mechanics. It does not calibrate market quotes, establish arbitrage, or demonstrate a trading edge.

## Exercises

1. Compute the call payoff for ST=120 and K=100.
2. Compute e^(-0.03 times 4).
3. Explain why bisection needs a bracket.
4. Explain why finite-difference Greeks depend on h.
