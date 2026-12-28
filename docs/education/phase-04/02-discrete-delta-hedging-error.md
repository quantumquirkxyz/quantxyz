# Phase 4 — Discrete delta hedging error

## Accounting setup and assumptions

Consider a long one-unit European option. At (t_0), its value is (V_0), the
spot is (S_0), and the model delta is (Delta_0). The hedge holds
(-Delta_0) underlying units and finances the residual cash. Over
(Delta t=t_1-t_0), assume deterministic continuously compounded financing at
(r), no transaction costs, no slippage, no stochastic rates, no dividends, no
early exercise, and no rebalancing between (t_0) and (t_1).

The initial cash account is

\[
B_0=\Delta_0S_0-V_0.
\]

At (t_1), the portfolio value after closing the option and stock hedge is

\[
\Pi_1=V_1-\Delta_0S_1+B_0e^{r\Delta t}.
\]

With a per-share cash dividend (D) paid during the interval, the short stock
position owes (Delta_0D), so

\[
\Pi_1=V_1-\Delta_0S_1+(Δ_0S_0-V_0)e^{r\Delta t}-Delta_0D.
\]

This is the discrete hedging residual used by
`quantxyz.pricing.one_step_delta_hedge_pnl`. It is not automatically a P&L
series for a continuously rebalanced strategy.

## Complete numerical calculation

Take (V_0=8.00), (S_0=100.00), (Delta_0=0.55), (r=0.05),
(Delta t=0.25), (V_1=10.20), (S_1=103.00), and (D=0).

1. Initial cash:

   \[
   B_0=0.55(100)-8=55-8=47.
   \]

2. Accumulated cash:

   \[
   B_1=47e^{0.05(0.25)}=47e^{0.0125}\approx47.5915.
   \]

3. Stock-hedge value:

   \[
   -\Delta_0S_1=-0.55(103)=-56.65.
   \]

4. Terminal residual:

   \[
   \Pi_1=10.20-56.65+47.5915\approx1.1415.
   \]

The sign depends on the convention and position. Here positive means the
long-option-plus-short-delta portfolio has positive terminal residual under the
specified cash-account convention. It is not evidence of a riskless gain:
future spot paths, volatility, rebalancing, costs, and model error have not been
integrated.

## Why the residual exists

Continuous-time replication would require continuous rebalancing and the exact
model volatility and financing assumptions. With one hedge interval, the delta
is frozen at (Delta_0), so the option's nonlinear exposure is not fully
offset. A second-order local approximation makes this visible:

\[
V_1\approx V_0+\Delta_0\Delta S
 +\frac12\Gamma_0(\Delta S)^2+Theta_0\Delta t,
\]

where (Delta S=S_1-S_0). The first-order spot term is offset by the stock
hedge, while gamma and theta terms remain, together with financing and model
misspecification. This approximation is explanatory, not an exact identity.

## Reproducible pseudocode

```text
one_step_residual(V0, V1, S0, S1, delta0, rate, dt, dividend=0):
    assert V0 >= 0 and V1 >= 0
    assert S0 > 0 and S1 > 0 and dt >= 0
    initial_cash = delta0 * S0 - V0
    financed_cash = initial_cash * exp(rate * dt)
    stock_leg = -delta0 * S1
    dividend_payment = -delta0 * dividend
    return V1 + stock_leg + financed_cash + dividend_payment
```

For a multi-period experiment, record each rebalance timestamp, option mark,
spot price, delta, cash balance, transaction cost, and data source. Recompute
the cash account recursively; do not treat the one-step formula as a substitute
for a ledger.

## Error decomposition for a study

Report at least four distinct components:

1. **Model error:** the assumed volatility, rates, dividends, or dynamics differ
   from the data-generating process.
2. **Discretization error:** the hedge is rebalanced at finite intervals rather
   than continuously.
3. **Market-data error:** marks are stale, non-executable, misaligned, or use
   inconsistent timestamps.
4. **Friction error:** fees, spread crossing, slippage, impact, and funding are
   omitted or misspecified.

A valid empirical result must state which components are included and which are
not. It must not report a residual as a trading edge without costs, capacity,
pathwise risk, and out-of-sample validation.

