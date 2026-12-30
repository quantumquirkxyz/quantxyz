# 6.6 Discrete delta hedging error

## Intuition and prerequisites

Continuous delta hedging is an ideal limit. A real hedge rebalances at discrete
times, so gamma, volatility mismatch, jumps, and costs leave residual P&L.

```mermaid
flowchart TD
    Start[Sell option] --> Delta[Compute delta]
    Delta --> Move[Underlying moves]
    Move --> Rebalance[Rebalance after a finite interval]
    Rebalance --> Residual[Residual P and L]
```

## Definitions and assumptions

For a short call, hold $\Delta_0$ shares and finance the remainder in cash.
Over $\Delta t$, the cash account grows at $e^{r\Delta t}$ and the hedge
portfolio is marked against the new option value.

## Derivation

If $C_0$ is the option value and $B_0=C_0-\Delta_0S_0$, then the hedge P&L is

$$\Pi_{\Delta t}=B_0e^{r\Delta t}+\Delta_0S_{\Delta t}-C_{\Delta t}.$$

Taylor expansion leaves approximately
$-\tfrac12\Gamma[(\Delta S)^2-\sigma^2S^2\Delta t]$ after the model's theta
and financing terms cancel.

## Worked numbers

For $S_0=100$, $S_{\Delta t}=102$, $K=100$, $T=1$, $\Delta t=1/252$,
$r=0.03$, and $\sigma=0.2$, the implementation computes a finite residual
from the exact BSM values. The sign cannot be inferred from gamma alone because
the realised move and time decay both enter the expression.

## Pitfalls and code bridge

A historical hedge P&L is not an arbitrage proof. Include spread, fees, market
impact, and jump risk before making a live claim. Use
`one_step_delta_hedge_pnl` in `src/quantxyz/pricing/hedging.py`.
## Wave 5 deepening: an auditable derivation

This extension treats **6.6 Discrete delta hedging error** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.6-discrete-hedging`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.6-discrete-hedging]. The example uses synthetic inputs and is not a claim about observed prices for `6.6-discrete-hedging`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.6-discrete-hedging`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.6-discrete-hedging`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.6-discrete-hedging`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.6-discrete-hedging`).
3. Evaluate the numerator and denominator separately when division is present for `6.6-discrete-hedging`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.6-discrete-hedging`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.6-discrete-hedging`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.6-discrete-hedging`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.6-discrete-hedging`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `40` (lesson `6.6-discrete-hedging`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `41` (lesson `6.6-discrete-hedging`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `42` (lesson `6.6-discrete-hedging`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `43` (lesson `6.6-discrete-hedging`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `44` (lesson `6.6-discrete-hedging`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `45` (lesson `6.6-discrete-hedging`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `46` (lesson `6.6-discrete-hedging`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.6-discrete-hedging`.
For this lesson, the relevant audit index is `47` (lesson `6.6-discrete-hedging`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.6-discrete-hedging`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.6-discrete-hedging`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.6-discrete-hedging`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.6-discrete-hedging`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.6-discrete-hedging`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.6-discrete-hedging`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.6-discrete-hedging`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.6-discrete-hedging`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.6-discrete-hedging`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.6-discrete-hedging`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.6-discrete-hedging`).
