# Quantitative-math symbols and LaTeX guide

This reference follows the curriculum order: algebra, calculus, probability,
finance, optimization, and software notation. Each symbol includes meaning,
typical units, and an interpretation.

## Core symbols

| Symbol | Meaning | Typical units | Beginner interpretation |
|---|---|---|---|
| $x,y$ | scalar values | problem-dependent | one number |
| $\mathbf{x}$ | vector | mixed or common units | ordered list of numbers |
| $A$ | matrix / linear map | input-output units | table that transforms vectors |
| $\|x\|$ | norm | units of $x$ | size or distance |
| $x^\top y$ | dot product | product of units | alignment between vectors |
| $\nabla f$ | gradient | output/input units | direction of steepest increase |
| $H_f$ | Hessian | output/input$^2$ | local curvature |
| $\lambda$ | eigenvalue or multiplier | equation-dependent | scale factor or constraint price |
| $\partial$ | partial derivative | output/input | sensitivity with other inputs fixed |
| $\int$ | integral | quantity × unit | accumulated area or expectation |
| $\sum$ | finite sum | quantity | add indexed values |
| $\lim$ | limit | quantity | behavior near a boundary |

## Probability and stochastic processes

| Symbol | Meaning | Units / convention |
|---|---|---|
| $(\Omega,\mathcal F,\mathbb P)$ | probability space | outcomes, events, probability measure |
| $X$ | random variable | domain-specific |
| $\mathbb E[X]$ | expectation | units of $X$ |
| $\operatorname{Var}(X)$ | variance | units of $X^2$ |
| $\operatorname{Cov}(X,Y)$ | covariance | units of $XY$ |
| $\rho$ | correlation | dimensionless, in $[-1,1]$ |
| $F_X$ | CDF | probability in $[0,1]$ |
| $f_X$ | density | inverse units of $X$ |
| $W_t$ | Brownian motion | often $\sqrt{\text{years}}$ |
| $dW_t$ | Brownian increment | $\sqrt{dt}$ |
| $\sigma$ | diffusion / volatility | inverse $\sqrt{\text{time}}$ |
| $\mu$ | drift | inverse time for returns |
| $dX_t=\mu_tdt+\sigma_tdW_t$ | SDE | state units |

## Quant finance notation

| Symbol | Meaning | Typical units |
|---|---|---|
| $S_t$ | spot price at time $t$ | currency |
| $K$ | option strike | currency |
| $T$ | maturity | years |
| $r$ | continuously compounded rate | per year |
| $q$ | dividend yield | per year |
| $\sigma$ | implied or realized volatility | inverse $\sqrt{\text{year}}$ |
| $C,P$ | call and put values | currency |
| $\Delta,\Gamma,\mathcal V$ | delta, gamma, vega | sensitivity-specific |
| $D(t,T)$ | discount factor | dimensionless |
| $w$ | portfolio weights | dimensionless |
| $\Sigma$ | covariance matrix | return$^2$ |
| $\operatorname{VaR}_\alpha$ | loss quantile | currency or return |
| $\operatorname{CVaR}_\alpha$ | expected tail loss | currency or return |

## LaTeX patterns

Use $...$ for inline math and a standalone display block:

~~~markdown
The discount factor is $D(0,T)=e^{-rT}$.

$$
D(0,T)=e^{-rT}.
$$
~~~

Never put a double-dollar display block in the middle of a sentence or table cell. Use \% for a
percent sign inside math, \times for multiplication, \theta for theta, and
\tau for tau. Prefer \frac{a}{b} over old TeX shorthand. Define a symbol
before using it in a new argument.

## Reading equations as software contracts

For every equation ask: what are the inputs, what are their units, what
assumptions make it valid, and what limiting case should be tested? For example,
$D(0,0)=1$ is a boundary test for discounting. A Python function should reject
negative maturity if its mathematical domain is $T\geq0$. The equation is both
a derivation and an API contract.

## Competence check

Rewrite $dS_t=\mu S_tdt+\sigma S_tdW_t$ in words, label every unit, and explain
why $dW_t$ scales as $\sqrt{dt}$. Then write one pytest assertion for $D(0,0)=1$
and one negative-input test for $T<0$.
