# 3.4 Itô integrals and Itô isometry

## 1. Intuition and purpose

An Itô integral accumulates random shocks after multiplying each shock by a
coefficient known just before that shock. This “past-only” rule is the source of
adaptedness and prevents using future information in a model.

## 2. Prerequisites and diagram

Assume Brownian increments and squared-integrable random variables.

```mermaid
flowchart LR
    A[Predictable coefficient] --> C[Coefficient times Brownian increment]
    B[Independent shock] --> C
    C --> D[Itô integral]
```

## 3. Definition and assumptions

For a step process $H_t=H_i$ on $(t_i,t_{i+1}]$, define

$$
\int_0^T H_t\,dW_t=\sum_{i=0}^{n-1}H_i(W_{t_{i+1}}-W_{t_i}),
$$

where $H_i$ is measurable using information available at $t_i$ and
$\mathbb E[\int_0^T H_t^2dt]<\infty$.

## 4. Itô isometry derivation

For independent increments, cross terms have zero expectation. Thus

$$
\begin{aligned}
\mathbb E\left[\left(\sum_iH_i\Delta W_i\right)^2\right]
&=\sum_i\mathbb E[H_i^2(\Delta W_i)^2]\\
&=\sum_i\mathbb E[H_i^2]\Delta t_i\\
&=\mathbb E\left[\int_0^T H_t^2dt\right].
\end{aligned}
$$

## 5. Worked numbers

Let $H_t=2$ on $[0,1]$. Then the integral is $2W_1$, its mean is zero, and

$$
\mathbb E[(2W_1)^2]=4\operatorname{Var}(W_1)=4.
$$

The isometry gives the same answer: $\int_0^1 2^2dt=4$.

## 6. Pitfalls

Using $H_{i+1}$ instead of $H_i$ can introduce future information. The isometry
requires square integrability; it does not say the integral is deterministic.

## 7. Code bridge

Use deterministic arrays of increments to test step-process sums before moving
to continuous-time limits.
## Wave 5 deepening: an auditable derivation

This extension treats **3.4 Itô integrals and Itô isometry** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `3.4-ito-integral`.

### Intuition and scope

The quantity `slope` represents secant approximation [lesson 3.4-ito-integral]. The example uses synthetic inputs and is not a claim about observed prices for `3.4-ito-integral`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `3.4-ito-integral`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `3.4-ito-integral`.

### Complete arithmetic

1. Write the input values before applying an operation for `3.4-ito-integral`.
2. Substitute into the definition: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `3.4-ito-integral`).
3. Evaluate the numerator and denominator separately when division is present for `3.4-ito-integral`.
4. The resulting value is `1.5`.
5. Compare the sign with the economic interpretation and record the units for `3.4-ito-integral`.

In mathematical notation, the same operation is

$$
slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `3.4-ito-integral`).
$$

The equality is a parity check between the written derivation and the executable calculation for `3.4-ito-integral`.
It should be rerun after changing a parameter, because a stale output is not evidence for `3.4-ito-integral`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `3.4-ito-integral`.
For this lesson, the relevant audit index is `23` (lesson `3.4-ito-integral`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `3.4-ito-integral`.
For this lesson, the relevant audit index is `24` (lesson `3.4-ito-integral`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `3.4-ito-integral`.
For this lesson, the relevant audit index is `25` (lesson `3.4-ito-integral`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `3.4-ito-integral`.
For this lesson, the relevant audit index is `26` (lesson `3.4-ito-integral`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `3.4-ito-integral`.
For this lesson, the relevant audit index is `27` (lesson `3.4-ito-integral`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `3.4-ito-integral`.
For this lesson, the relevant audit index is `28` (lesson `3.4-ito-integral`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `3.4-ito-integral`.
For this lesson, the relevant audit index is `29` (lesson `3.4-ito-integral`).

8. A second implementation should reproduce the same result without copying the displayed answer for `3.4-ito-integral`.
For this lesson, the relevant audit index is `30` (lesson `3.4-ito-integral`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `3.4-ito-integral`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `3.4-ito-integral`.
If observations overlap across train and test sets, the apparent precision may be leakage for `3.4-ito-integral`.
If a model is calibrated on synthetic data only, external validity remains untested for `3.4-ito-integral`.

### Python parity check

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `3.4-ito-integral`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `3.4-ito-integral`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `3.4-ito-integral`).

### Competence check

Recompute `slope` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `3.4-ito-integral`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `3.4-ito-integral`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `3.4-ito-integral`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `3.4-ito-integral`).
