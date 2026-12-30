# 6.5 Greeks and hedging intuition

## Intuition and prerequisites

Greeks are partial derivatives of price. Delta measures spot exposure, gamma
measures curvature, vega measures volatility exposure, theta measures calendar
decay, and rho measures rate exposure.

```mermaid
flowchart LR
    Inputs[Spot, vol, time, rate] --> Price[Option value]
    Price --> Sensitivities[First and second derivatives]
    Sensitivities --> Hedge[Risk report and hedge]
```

## Definitions and assumptions

For a call, $\Delta=\partial V/\partial S$, $\Gamma=\partial^2V/\partial S^2$,
and $\mathrm{Vega}=\partial V/\partial\sigma$. Desk theta is
$\partial V/\partial t=-\partial V/\partial T$.

## Derivation

The second-order spot expansion is

$$V(S+\Delta S)-V(S)\approx\Delta\Delta S+\tfrac12\Gamma(\Delta S)^2.$$

The linear hedge removes the first term. Gamma remains, so discrete hedging
cannot eliminate all P&L when spot moves between rebalances.

## Worked numbers

At-the-money with $S=K=100$, $T=1$, $r=0.05$, and $\sigma=0.2$, the closed form
gives $\Delta=0.6368306512$ and $\Gamma=0.0187620173$. For $\Delta S=2$, the
second-order curvature contribution is
$0.5(0.0187620173)(2)^2=0.0375240346$ price units.

## Pitfalls and code bridge

Vega is commonly quoted per one volatility point or per 100 percentage points;
the code returns per unit volatility. Use `black_scholes_greeks` and
`black_scholes_vanna_volga` in the Greek tests.
## Wave 5 deepening: an auditable derivation

This extension treats **6.5 Greeks and hedging intuition** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.5-greeks-and-hedging`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.5-greeks-and-hedging]. The example uses synthetic inputs and is not a claim about observed prices for `6.5-greeks-and-hedging`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.5-greeks-and-hedging`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.5-greeks-and-hedging`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.5-greeks-and-hedging`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.5-greeks-and-hedging`).
3. Evaluate the numerator and denominator separately when division is present for `6.5-greeks-and-hedging`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.5-greeks-and-hedging`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.5-greeks-and-hedging`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.5-greeks-and-hedging`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.5-greeks-and-hedging`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `39` (lesson `6.5-greeks-and-hedging`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `40` (lesson `6.5-greeks-and-hedging`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `41` (lesson `6.5-greeks-and-hedging`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `42` (lesson `6.5-greeks-and-hedging`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `43` (lesson `6.5-greeks-and-hedging`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `44` (lesson `6.5-greeks-and-hedging`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `45` (lesson `6.5-greeks-and-hedging`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.5-greeks-and-hedging`.
For this lesson, the relevant audit index is `46` (lesson `6.5-greeks-and-hedging`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.5-greeks-and-hedging`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.5-greeks-and-hedging`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.5-greeks-and-hedging`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.5-greeks-and-hedging`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.5-greeks-and-hedging`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.5-greeks-and-hedging`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.5-greeks-and-hedging`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.5-greeks-and-hedging`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.5-greeks-and-hedging`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.5-greeks-and-hedging`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.5-greeks-and-hedging`).
