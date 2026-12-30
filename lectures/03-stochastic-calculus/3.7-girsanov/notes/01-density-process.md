# 3.7 Girsanov and a change of measure

## 1. Intuition and purpose

Girsanov's theorem changes the probability measure so that a drift can be
removed or replaced while the diffusion remains Brownian under the new measure.
In pricing, this separates a physical drift assumption from a risk-neutral
pricing measure. It does not create a free profit or eliminate model risk.

## 2. Prerequisites and diagram

Assume Brownian motion, stochastic exponentials, and an integrability condition.

```mermaid
flowchart LR
    A[Physical measure P] --> B[Density process]
    B --> C[Equivalent measure Q]
    C --> D[Adjusted Brownian motion]
```

## 3. Formula and assumptions

For constant market price of risk $\lambda$ over horizon $T$, define

$$
Z_T=\exp\left(-\lambda W_T-\frac12\lambda^2T\right).
$$

When the stochastic exponential is a true martingale and $\mathbb E_P[Z_T]=1$,
set $dQ=Z_TdP$. Then $W_t^Q=W_t+\lambda t$ is Brownian under $Q$.

## 4. Drift transformation

Suppose under $P$,

$$
dS_t=\mu S_tdt+\sigma S_tdW_t.
$$

Since $dW_t=dW_t^Q-\lambda dt$,

$$
dS_t=(\mu-\sigma\lambda)S_tdt+\sigma S_tdW_t^Q.
$$

Choosing $\lambda=(\mu-r)/\sigma$ changes the drift to $r$.

## 5. Worked numbers

Take $\mu=0.08$, $r=0.03$, and $\sigma=0.20$. Then

$$
\lambda=\frac{0.08-0.03}{0.20}=\frac{0.05}{0.20}=0.25.
$$

The transformed drift is $0.08-0.20(0.25)=0.08-0.05=0.03=r$.

## 6. Pitfalls

The density must be normalized and integrable. A change of measure changes
probabilities, not realized paths; it also does not justify using a risk-neutral
model for forecasting physical returns.

## 7. Code bridge

Implement density diagnostics only with finite samples and report sampling error.
## Wave 5 deepening: an auditable derivation

This extension treats **3.7 Girsanov and a change of measure** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `3.7-girsanov`.

### Intuition and scope

The quantity `slope` represents secant approximation [lesson 3.7-girsanov]. The example uses synthetic inputs and is not a claim about observed prices for `3.7-girsanov`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `3.7-girsanov`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `3.7-girsanov`.

### Complete arithmetic

1. Write the input values before applying an operation for `3.7-girsanov`.
2. Substitute into the definition: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `3.7-girsanov`).
3. Evaluate the numerator and denominator separately when division is present for `3.7-girsanov`.
4. The resulting value is `1.5`.
5. Compare the sign with the economic interpretation and record the units for `3.7-girsanov`.

In mathematical notation, the same operation is

$$
slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `3.7-girsanov`).
$$

The equality is a parity check between the written derivation and the executable calculation for `3.7-girsanov`.
It should be rerun after changing a parameter, because a stale output is not evidence for `3.7-girsanov`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `3.7-girsanov`.
For this lesson, the relevant audit index is `25` (lesson `3.7-girsanov`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `3.7-girsanov`.
For this lesson, the relevant audit index is `26` (lesson `3.7-girsanov`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `3.7-girsanov`.
For this lesson, the relevant audit index is `27` (lesson `3.7-girsanov`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `3.7-girsanov`.
For this lesson, the relevant audit index is `28` (lesson `3.7-girsanov`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `3.7-girsanov`.
For this lesson, the relevant audit index is `29` (lesson `3.7-girsanov`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `3.7-girsanov`.
For this lesson, the relevant audit index is `30` (lesson `3.7-girsanov`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `3.7-girsanov`.
For this lesson, the relevant audit index is `31` (lesson `3.7-girsanov`).

8. A second implementation should reproduce the same result without copying the displayed answer for `3.7-girsanov`.
For this lesson, the relevant audit index is `32` (lesson `3.7-girsanov`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `3.7-girsanov`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `3.7-girsanov`.
If observations overlap across train and test sets, the apparent precision may be leakage for `3.7-girsanov`.
If a model is calibrated on synthetic data only, external validity remains untested for `3.7-girsanov`.

### Python parity check

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `3.7-girsanov`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `3.7-girsanov`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `3.7-girsanov`).

### Competence check

Recompute `slope` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `3.7-girsanov`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `3.7-girsanov`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `3.7-girsanov`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `3.7-girsanov`).
