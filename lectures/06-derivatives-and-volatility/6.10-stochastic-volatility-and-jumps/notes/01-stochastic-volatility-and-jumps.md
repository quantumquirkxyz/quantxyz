# 6.10 Stochastic volatility and jumps

## Intuition and prerequisites

Constant volatility cannot reproduce every smile or time-series feature. A
stochastic-volatility model lets variance evolve; a jump model adds discontinuous
returns. Both introduce parameters and model risk beyond BSM.

```mermaid
flowchart TD
    Spot[Spot diffusion] --> Return[Continuous return]
    Variance[Variance process] --> Return
    Jump[Poisson jump process] --> Return
    Return --> Pricing[Monte Carlo or characteristic function]
```

## Definitions and assumptions

The Heston model uses

$$dS_t=rS_tdt+\sqrt{v_t}S_tdW_t^S,$$

$$dv_t=\kappa(\theta-v_t)dt+\xi\sqrt{v_t}dW_t^v,
\qquad dW_t^SdW_t^v=\rho dt.$$

Merton's jump-diffusion adds compound Poisson jumps to the log return.

## Derivation and worked numbers

For a one-step Euler variance update with $v_0=0.04$, $\kappa=2$,
$\theta=0.04$, $\xi=0.3$, $\Delta t=1/252$, and a zero variance shock,

$$v_1=v_0+2(0.04-0.04)/252=0.04.$$

If one jump of size $J=-0.08$ occurs in a return with diffusion component
$0.01$, the log return is $0.01-0.08=-0.07$, a $6.76\%$ simple return because
$e^{-0.07}-1=-0.06760618$.

## Pitfalls and code bridge

Euler can produce negative variance, and jump intensity is not identifiable
from a short sample without strong assumptions. Calibration must specify the
measure, objective, constraints, and out-of-sample test. This track connects to
the existing typed pricing and calibration modules rather than claiming a
complete Heston production engine.
