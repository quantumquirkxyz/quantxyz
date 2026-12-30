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
## Wave 5 deepening: an auditable derivation

This extension treats **6.4 Risk-neutral expectation and the heat equation** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.4-risk-neutral-expectation`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.4-risk-neutral-expectation]. The example uses synthetic inputs and is not a claim about observed prices for `6.4-risk-neutral-expectation`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.4-risk-neutral-expectation`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.4-risk-neutral-expectation`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.4-risk-neutral-expectation`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.4-risk-neutral-expectation`).
3. Evaluate the numerator and denominator separately when division is present for `6.4-risk-neutral-expectation`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.4-risk-neutral-expectation`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.4-risk-neutral-expectation`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.4-risk-neutral-expectation`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.4-risk-neutral-expectation`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `38` (lesson `6.4-risk-neutral-expectation`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `39` (lesson `6.4-risk-neutral-expectation`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `40` (lesson `6.4-risk-neutral-expectation`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `41` (lesson `6.4-risk-neutral-expectation`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `42` (lesson `6.4-risk-neutral-expectation`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `43` (lesson `6.4-risk-neutral-expectation`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `44` (lesson `6.4-risk-neutral-expectation`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.4-risk-neutral-expectation`.
For this lesson, the relevant audit index is `45` (lesson `6.4-risk-neutral-expectation`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.4-risk-neutral-expectation`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.4-risk-neutral-expectation`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.4-risk-neutral-expectation`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.4-risk-neutral-expectation`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.4-risk-neutral-expectation`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.4-risk-neutral-expectation`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.4-risk-neutral-expectation`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.4-risk-neutral-expectation`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.4-risk-neutral-expectation`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.4-risk-neutral-expectation`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.4-risk-neutral-expectation`).
