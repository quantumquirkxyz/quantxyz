# Geometric Brownian motion and discretization

## 1. Brownian motion

A standard Brownian motion (W_t) satisfies (W_0=0), has independent increments, and
\[
W_{t+\Delta t}-W_t\sim N(0,\Delta t).
\]
Here (t\) is time, (\Delta t>0) is a time step, and (N(0,\Delta t)) is a normal random variable with mean zero and variance (\Delta t). Thus a simulation draws (Z\sim N(0,1)) and sets
\[
\Delta W=\sqrt{\Delta t}\,Z.
\]

## 2. The GBM model

Geometric Brownian motion (S_t) is defined by the stochastic differential equation
\[
dS_t=\mu S_t\,dt+\sigma S_t\,dW_t,
\qquad S_0>0.
\]
The symbols are:

- (S_t): state or price, in currency units;
- (\mu): drift rate, in inverse-time units;
- (\sigma>0): volatility rate, in inverse-square-root-time units;
- (dt): infinitesimal time increment;
- (dW_t): Brownian increment.

This is a model assumption, not a claim that market prices literally follow GBM.

## 3. Exact solution using Itô's formula

Let (f(s)=\ln s). Then
\[
f'(s)=\frac1s,
\qquad
f''(s)=-\frac1{s^2}.
\]

Itô's formula for (f(S_t)) is
\[
df(S_t)=f'(S_t)dS_t+\frac12f''(S_t)(dS_t)^2.
\]

Substitute (dS_t=\mu S_tdt+\sigma S_tdW_t):
\[
d\ln S_t
=\frac1{S_t}(\mu S_tdt+\sigma S_tdW_t)
-\frac1{2S_t^2}(dS_t)^2.
\]

The quadratic-variation rule is ((dW_t)^2=dt), while (dt,dW_t=0) and ((dt)^2=0). Hence
\[
(dS_t)^2=(\sigma S_tdW_t)^2
=\sigma^2S_t^2dt.
\]

Therefore:
\[
d\ln S_t
=\mu dt+\sigma dW_t-\frac12\sigma^2dt
=\left(\mu-\frac12\sigma^2\right)dt+\sigma dW_t.
\]

Integrate from (0) to (t):
\[
\ln S_t-\ln S_0
=\left(\mu-\frac12\sigma^2\right)t+\sigma W_t.
\]

Exponentiate:
\[
\boxed{
S_t=S_0\exp\left[
\left(\mu-\frac12\sigma^2\right)t+\sigma W_t
\right].}
\]

The (-\frac12\sigma^2) term is the Itô correction. Omitting it changes the model.

## 4. Euler–Maruyama

Over a finite step (\Delta t), replace differentials by increments:
\[
S_{n+1}^{E}
=S_n^E+\mu S_n^E\Delta t+\sigma S_n^E\Delta W_n.
\]
Factoring (S_n^E):
\[
\boxed{
S_{n+1}^{E}
=S_n^E\left(1+\mu\Delta t+\sigma\sqrt{\Delta t}Z_n\right).}
\]

This is an approximation because the coefficients are evaluated at the left endpoint.

## 5. Milstein

The scalar Milstein update adds the first derivative of the diffusion coefficient. Let (b(s)=\sigma s), so (b'(s)=\sigma). The update is
\[
S_{n+1}^{M}
=S_n^M+\mu S_n^M\Delta t+\sigma S_n^M\Delta W_n
+\frac12b(S_n^M)b'(S_n^M)((\Delta W_n)^2-\Delta t).
\]
Substitute (b(s)=\sigma s):
\[
\boxed{
S_{n+1}^{M}
=S_n^M+\mu S_n^M\Delta t+\sigma S_n^M\Delta W_n
+\frac12\sigma^2S_n^M((\Delta W_n)^2-\Delta t).}
\]

## 6. Strong and weak convergence

For a path approximation (S_T^{\Delta t}) and exact terminal value (S_T):

- **Strong error** measures pathwise distance, for example
  \[
  e_{strong}(\Delta t)=\left(\mathbb{E}|S_T^{\Delta t}-S_T|^2\right)^{1/2}.
  \]
- **Weak error** measures a function of the distribution, for example
  \[
  e_{weak}(\Delta t)
  =|\mathbb{E}[g(S_T^{\Delta t})]-\mathbb{E}[g(S_T)]|.
  \]

If (e(\Delta t)\approx C(\Delta t)^p), then taking logarithms gives
\[
\log e\approx\log C+p\log\Delta t.
\]
Thus the slope of a log-log plot estimates the convergence order (p).

## 7. Antithetic estimator

For a payoff (g(S_T)), use paired paths driven by (Z) and (-Z):
\[
Y^+=g(S_T(Z)),\qquad Y^-=g(S_T(-Z)).
\]
The antithetic estimate is
\[
\hat{V}_{anti}=\frac1M\sum_{i=1}^{M}\frac{Y_i^++Y_i^-}{2}.
\]
Linearity of expectation gives the same target expectation when both paths have the same marginal distribution. The variance may decrease because the paired payoffs can be negatively correlated, but this is empirical and must be measured.

```mermaid
flowchart LR
  A["Z ~ N(0,1)"] --> B["ΔW = √Δt Z"]
  B --> C["Euler or Milstein update"]
  C --> D["Terminal S_T"]
  D --> E["Error, payoff, or plot"]
```

## Limitations

GBM has constant parameters and lognormal states; real markets exhibit jumps, stochastic volatility, dependence, frictions, and regime changes. Convergence plots validate an implementation under a specified synthetic model; they do not validate the model for trading.

## Sources

See [references.md](../references.md).
