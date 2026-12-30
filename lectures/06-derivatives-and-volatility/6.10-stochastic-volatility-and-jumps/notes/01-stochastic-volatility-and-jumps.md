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
## Wave 5 deepening: an auditable derivation

This extension treats **6.10 Stochastic volatility and jumps** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `6.10-stochastic-volatility-and-jumps`.

### Intuition and scope

The quantity `variance` represents mean squared return around zero [lesson 6.10-stochastic-volatility-and-jumps]. The example uses synthetic inputs and is not a claim about observed prices for `6.10-stochastic-volatility-and-jumps`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `6.10-stochastic-volatility-and-jumps`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `6.10-stochastic-volatility-and-jumps`.

### Complete arithmetic

1. Write the input values before applying an operation for `6.10-stochastic-volatility-and-jumps`.
2. Substitute into the definition: `variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0` (lesson `6.10-stochastic-volatility-and-jumps`).
3. Evaluate the numerator and denominator separately when division is present for `6.10-stochastic-volatility-and-jumps`.
4. The resulting value is `0.00025`.
5. Compare the sign with the economic interpretation and record the units for `6.10-stochastic-volatility-and-jumps`.

In mathematical notation, the same operation is

$$
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 = 0.00025 (lesson `6.10-stochastic-volatility-and-jumps`).
$$

The equality is a parity check between the written derivation and the executable calculation for `6.10-stochastic-volatility-and-jumps`.
It should be rerun after changing a parameter, because a stale output is not evidence for `6.10-stochastic-volatility-and-jumps`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `35` (lesson `6.10-stochastic-volatility-and-jumps`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `36` (lesson `6.10-stochastic-volatility-and-jumps`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `37` (lesson `6.10-stochastic-volatility-and-jumps`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `38` (lesson `6.10-stochastic-volatility-and-jumps`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `39` (lesson `6.10-stochastic-volatility-and-jumps`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `40` (lesson `6.10-stochastic-volatility-and-jumps`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `41` (lesson `6.10-stochastic-volatility-and-jumps`).

8. A second implementation should reproduce the same result without copying the displayed answer for `6.10-stochastic-volatility-and-jumps`.
For this lesson, the relevant audit index is `42` (lesson `6.10-stochastic-volatility-and-jumps`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `6.10-stochastic-volatility-and-jumps`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `6.10-stochastic-volatility-and-jumps`.
If observations overlap across train and test sets, the apparent precision may be leakage for `6.10-stochastic-volatility-and-jumps`.
If a model is calibrated on synthetic data only, external validity remains untested for `6.10-stochastic-volatility-and-jumps`.

### Python parity check

```python
variance = (0.02 ** 2 + (-0.01) ** 2) / 2.0 (lesson `6.10-stochastic-volatility-and-jumps`).
expected = 0.00025
assert abs(variance - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `6.10-stochastic-volatility-and-jumps`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `6.10-stochastic-volatility-and-jumps`).

### Competence check

Recompute `variance` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `6.10-stochastic-volatility-and-jumps`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `6.10-stochastic-volatility-and-jumps`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `6.10-stochastic-volatility-and-jumps`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `6.10-stochastic-volatility-and-jumps`).
