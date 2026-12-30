# 6.4 Risk-neutral expectation and the heat equation

## Intuition and prerequisites

Once the hedged PDE is known, pricing can be written as a discounted expected
payoff under a pricing measure. “Risk-neutral” means the drift used for pricing
is the financing rate, not that investors are literally risk neutral.

```mermaid
flowchart TD
    PDE[Pricing PDE] --> Measure[Equivalent pricing measure]
    Measure --> Distribution[Lognormal terminal distribution]
    Distribution --> Expectation[Discounted payoff expectation]
```

## Definitions and assumptions

Under $\mathbb Q$, $dS_t=(r-q)S_tdt+\sigma S_tdW_t^{\mathbb Q}$. For an integrable
European payoff $H(S_T)$,

$$V_0=e^{-rT}\mathbb E^{\mathbb Q}[H(S_T)].$$

## Derivation

Integrating the SDE gives

$$S_T=S_0\exp((r-q-\tfrac12\sigma^2)T+\sigma\sqrt{T}Z),\quad Z\sim N(0,1).$$

Substituting this random variable into $H$ and integrating against the normal
density produces the price. The BSM formula is the closed-form evaluation for
$H=(S_T-K)^+$ or $(K-S_T)^+$.

## Worked numbers

With $S_0=100$, $r=0.05$, $q=0$, $\sigma=0.2$, $T=1$, the expected terminal
spot is $100e^{0.05}=105.1271096$. Discounting gives
$e^{-0.05}(105.1271096)=100$, as required by the martingale property of the
discounted stock. This checks the drift and discounting arithmetic separately
from the option integral.

## Pitfalls and code bridge

The pricing measure is not the physical forecasting measure. Replacing $r-q$
with an estimated historical drift changes the model. Use
`black_scholes_price` and compare the risk-neutral parity in the notebook.
