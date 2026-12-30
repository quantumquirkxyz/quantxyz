# 0.1 Market map: what a quant actually measures

## Intuition

A quant converts an economic question into an observable payoff, a data set,
an estimator, and a decision rule. Pricing asks for a present value; research
asks whether a conditional expectation differs from a benchmark; risk asks how
bad the distribution can become. These are different questions.

## Definition and derivation

For a position with future cash flow $X_T$, a deterministic continuously
compounded discount rate $r$, and maturity $T$, the no-arbitrage value under
the modelling assumptions is

$$V_0=e^{-rT}X_T.$$

If $X_T$ is random, a risk-neutral model instead uses

$$V_0=e^{-rT}\mathbb{E}^{\mathbb{Q}}[X_T].$$

The measure $\mathbb{Q}$ is a pricing device, not a claim that investors have
risk-neutral preferences. A statistical forecast under the physical measure
$\mathbb{P}$ answers a different question.

## Complete worked numbers

Suppose a one-year payoff is $110$, $r=0.05$, and the model is deterministic.
Then $e^{-0.05}=0.9512294245$, so

$$V_0=0.9512294245\times110=104.6356367.$$

Changing the question to a 50/50 payoff of $80$ or $140$ gives an expected
payoff of $(80+140)/2=110$ only under equal probabilities; it does not make
the payoff riskless.

## Python parity check

```python
from math import exp

assert abs(exp(-0.05) * 110.0 - 104.6356367) < 1e-7
```

## Limitations

The calculation omits credit risk, funding, taxes, liquidity, and model error.
The next notes turn the market map into numerical research practice.
