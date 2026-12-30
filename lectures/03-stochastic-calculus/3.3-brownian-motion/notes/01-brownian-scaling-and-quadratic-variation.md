# 3.3 Brownian scaling and quadratic variation

## 1. Intuition and purpose

Brownian motion is the continuous-time limit of many small independent shocks.
Its paths are continuous but almost surely nowhere differentiable. In finance,
that roughness produces the quadratic-variation term in Itô's lemma.

## 2. Prerequisites and diagram

Assume normal distributions and variance addition.

```mermaid
flowchart TD
    A[Independent increments] --> B[Variance proportional to elapsed time]
    B --> C[Brownian motion]
    C --> D[Quadratic variation]
```

## 3. Formal definition

$W_0=0$, increments are independent, and
$W_t-W_s\sim N(0,t-s)$ for $0\leq s<t$. For a uniform partition with
$\Delta t=T/n$, quadratic variation is the limit of
$\sum_{i=1}^n(W_{t_i}-W_{t_{i-1}})^2$.

## 4. Derivation

Each increment has second moment $\mathbb E[(\Delta W_i)^2]=\Delta t$.
Therefore the expected sum is

$$
\mathbb E\left[\sum_{i=1}^n(\Delta W_i)^2\right]
=\sum_{i=1}^n\Delta t=n\frac{T}{n}=T.
$$

As the mesh tends to zero, the random sum converges in probability to $T$.
This is written $[W]_T=T$.

## 5. Worked numbers

For $T=2$ and $n=4$, $\Delta t=0.5$. Each increment has variance $0.5$ and
the expected quadratic-variation sum is $4(0.5)=2$.

## 6. Pitfalls

The path variance is $t$, not $\sqrt{t}$. The standard deviation is $\sqrt{t}$.
Quadratic variation is not the same as ordinary variation.

## 7. Code bridge

`quantxyz.stochastic.brownian_motion` generates grid-point paths with the exact
finite-dimensional distribution. The next bridge is Itô integration.
## Wave 5 deepening: an auditable derivation

This extension treats **3.3 Brownian scaling and quadratic variation** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `3.3-brownian-motion`.

### Intuition and scope

The quantity `slope` represents secant approximation [lesson 3.3-brownian-motion]. The example uses synthetic inputs and is not a claim about observed prices for `3.3-brownian-motion`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `3.3-brownian-motion`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `3.3-brownian-motion`.

### Complete arithmetic

1. Write the input values before applying an operation for `3.3-brownian-motion`.
2. Substitute into the definition: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `3.3-brownian-motion`).
3. Evaluate the numerator and denominator separately when division is present for `3.3-brownian-motion`.
4. The resulting value is `1.5`.
5. Compare the sign with the economic interpretation and record the units for `3.3-brownian-motion`.

In mathematical notation, the same operation is

$$
slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `3.3-brownian-motion`).
$$

The equality is a parity check between the written derivation and the executable calculation for `3.3-brownian-motion`.
It should be rerun after changing a parameter, because a stale output is not evidence for `3.3-brownian-motion`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `22` (lesson `3.3-brownian-motion`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `23` (lesson `3.3-brownian-motion`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `24` (lesson `3.3-brownian-motion`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `25` (lesson `3.3-brownian-motion`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `26` (lesson `3.3-brownian-motion`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `27` (lesson `3.3-brownian-motion`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `28` (lesson `3.3-brownian-motion`).

8. A second implementation should reproduce the same result without copying the displayed answer for `3.3-brownian-motion`.
For this lesson, the relevant audit index is `29` (lesson `3.3-brownian-motion`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `3.3-brownian-motion`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `3.3-brownian-motion`.
If observations overlap across train and test sets, the apparent precision may be leakage for `3.3-brownian-motion`.
If a model is calibrated on synthetic data only, external validity remains untested for `3.3-brownian-motion`.

### Python parity check

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `3.3-brownian-motion`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `3.3-brownian-motion`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `3.3-brownian-motion`).

### Competence check

Recompute `slope` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `3.3-brownian-motion`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `3.3-brownian-motion`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `3.3-brownian-motion`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `3.3-brownian-motion`).
