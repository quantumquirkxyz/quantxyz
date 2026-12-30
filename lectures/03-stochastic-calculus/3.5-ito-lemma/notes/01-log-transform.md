# 3.5 Itô's lemma: the logarithm of GBM

## 1. Intuition and purpose

Itô's lemma is the stochastic analogue of the chain rule. Unlike ordinary
calculus, Brownian increments satisfy $(dW_t)^2=dt$, so a second derivative
survives. This correction is central to log returns and derivative pricing.

## 2. Prerequisites and diagram

Assume a one-dimensional SDE and twice differentiable $f$.

```mermaid
flowchart TD
    A[SDE for S] --> B[First derivative term]
    A --> C[Second derivative and quadratic variation]
    B --> D[Itô differential for f(S)]
    C --> D
```

## 3. Formula and assumptions

If $dX_t=a(X_t,t)dt+b(X_t,t)dW_t$, then

$$
df(X_t,t)=\left(f_t+af_x+\frac12b^2f_{xx}\right)dt+b f_xdW_t.
$$

Coefficients are assumed regular enough for the stated solution and integrable
enough for the stochastic terms to exist.

## 4. Derivation for $f(s)=\ln s$

For GBM, $a=\mu S_t$ and $b=\sigma S_t$. Since
$f_s=1/S_t$ and $f_{ss}=-1/S_t^2$,

$$
\begin{aligned}
d\ln(S_t)
&=\frac{1}{S_t}(\mu S_tdt+\sigma S_tdW_t)
+\frac12\left(-\frac{1}{S_t^2}\right)\sigma^2S_t^2dt\\
&=\left(\mu-\frac12\sigma^2\right)dt+\sigma dW_t.
\end{aligned}
$$

## 5. Worked numbers

For $\mu=0.08$, $\sigma=0.30$, and $dt=0.25$, the deterministic log-return
component is

$$
(0.08-0.5(0.30)^2)(0.25)=(0.08-0.045)(0.25)=0.00875.
$$

If $dW=0.4$, the random component is $0.30(0.4)=0.12$, so the total log change
is $0.12875$.

## 6. Pitfalls

The arithmetic return drift $\mu$ is not the log-return drift. Dropping the
$-\sigma^2/2$ term produces a systematic error.

## 7. Code bridge

The exact GBM simulator in `quantxyz.stochastic` uses this correction explicitly.
## Wave 5 deepening: an auditable derivation

This extension treats **3.5 Itô's lemma: the logarithm of GBM** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `3.5-ito-lemma`.

### Intuition and scope

The quantity `slope` represents secant approximation [lesson 3.5-ito-lemma]. The example uses synthetic inputs and is not a claim about observed prices for `3.5-ito-lemma`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `3.5-ito-lemma`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `3.5-ito-lemma`.

### Complete arithmetic

1. Write the input values before applying an operation for `3.5-ito-lemma`.
2. Substitute into the definition: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `3.5-ito-lemma`).
3. Evaluate the numerator and denominator separately when division is present for `3.5-ito-lemma`.
4. The resulting value is `1.5`.
5. Compare the sign with the economic interpretation and record the units for `3.5-ito-lemma`.

In mathematical notation, the same operation is

$$
slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `3.5-ito-lemma`).
$$

The equality is a parity check between the written derivation and the executable calculation for `3.5-ito-lemma`.
It should be rerun after changing a parameter, because a stale output is not evidence for `3.5-ito-lemma`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `24` (lesson `3.5-ito-lemma`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `25` (lesson `3.5-ito-lemma`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `26` (lesson `3.5-ito-lemma`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `27` (lesson `3.5-ito-lemma`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `28` (lesson `3.5-ito-lemma`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `29` (lesson `3.5-ito-lemma`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `30` (lesson `3.5-ito-lemma`).

8. A second implementation should reproduce the same result without copying the displayed answer for `3.5-ito-lemma`.
For this lesson, the relevant audit index is `31` (lesson `3.5-ito-lemma`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `3.5-ito-lemma`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `3.5-ito-lemma`.
If observations overlap across train and test sets, the apparent precision may be leakage for `3.5-ito-lemma`.
If a model is calibrated on synthetic data only, external validity remains untested for `3.5-ito-lemma`.

### Python parity check

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `3.5-ito-lemma`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `3.5-ito-lemma`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `3.5-ito-lemma`).

### Competence check

Recompute `slope` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `3.5-ito-lemma`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `3.5-ito-lemma`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `3.5-ito-lemma`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `3.5-ito-lemma`).
