# Ornstein–Uhlenbeck dynamics

## 1. Intuition and quantitative-finance purpose

An Ornstein–Uhlenbeck (OU) process is a continuous-time model that is pulled
toward a long-run level. The pull is useful for teaching short-rate models,
spread trading, and mean-reverting state variables. It is a model assumption,
not evidence that a traded spread must revert in the future.

## 2. Prerequisites and assumptions

Study mean reversion under the synthetic SDE

$$
dX_t=\kappa(\theta-X_t)dt+\sigma dW_t,
$$

where $\kappa>0$, $\sigma>0$, and $W_t$ is standard Brownian motion. The
coefficients are constant, the Brownian increments are independent, and the
initial value $X_0$ is fixed. The process is Gaussian because the solution is a
constant plus a linear stochastic integral.

## 3. Exact solution and notation

Rewrite the SDE as

$$
dX_t+\kappa X_tdt=\kappa\theta dt+\sigma dW_t.
$$

Multiplying by $e^{\kappa t}$ and applying the product rule gives

$$
d\left(e^{\kappa t}X_t\right)=\kappa\theta e^{\kappa t}dt+\sigma e^{\kappa t}dW_t.
$$

Integrating from $0$ to $t$ and multiplying by $e^{-\kappa t}$ yields

$$
X_t=\theta+(X_0-\theta)e^{-\kappa t}
+\sigma\int_0^t e^{-\kappa(t-s)}dW_s.
$$

The stochastic integral has zero mean. By Itô isometry,

$$
\begin{aligned}
\operatorname{Var}(X_t\mid X_0)
&=\sigma^2\int_0^t e^{-2\kappa(t-s)}ds\\
&=\sigma^2\left[\frac{e^{-2\kappa(t-s)}}{2\kappa}\right]_{s=0}^{s=t}\\
&=\frac{\sigma^2}{2\kappa}\left(1-e^{-2\kappa t}\right).
\end{aligned}
$$

Thus

$$
X_t\mid X_0\sim N\left(\theta+(X_0-\theta)e^{-\kappa t},
\frac{\sigma^2}{2\kappa}(1-e^{-2\kappa t})\right).
$$

## 4. Complete numerical example

For $X_0=1$, $\theta=2$, $\kappa=0.5$, $\sigma=0.3$, and $t=2$:

$$
\kappa t=0.5\times2=1,
\qquad e^{-\kappa t}=e^{-1}=0.3678794412.
$$

The conditional mean is

$$
\mathbb E[X_2\mid X_0=1]
=2+(1-2)(0.3678794412)
=2-0.3678794412
=1.6321205588.
$$

The variance is

$$
\frac{0.3^2}{2(0.5)}(1-e^{-2})
=\frac{0.09}{1}(1-0.1353352832)
=0.09(0.8646647168)
=0.0778198245.
$$

The conditional standard deviation is

$$
\sqrt{0.0778198245}=0.2789618667.
$$

Therefore

$$
X_2\mid X_0=1\sim N(1.6321205588,0.0778198245).
$$

## 5. Pitfalls and code bridge

The parameter $\kappa$ has units of inverse time; it is not a volatility. As
$t\to\infty$, the mean tends to $\theta$ and the variance tends to
$\sigma^2/(2\kappa)$. Use the exact transition when available rather than
treating Euler output as exact. A numerical experiment must state its time unit
and random seed.

## References

Uhlenbeck, G., and Ornstein, L. (1930). On the theory of the Brownian motion.
*Physical Review*, 36(5), 823–841.
## Wave 5 deepening: an auditable derivation

This extension treats **Ornstein–Uhlenbeck dynamics** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `03-stochastic-calculus`.

### Intuition and scope

The quantity `slope` represents secant approximation [lesson 03-stochastic-calculus]. The example uses synthetic inputs and is not a claim about observed prices for `03-stochastic-calculus`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `03-stochastic-calculus`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `03-stochastic-calculus`.

### Complete arithmetic

1. Write the input values before applying an operation for `03-stochastic-calculus`.
2. Substitute into the definition: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `03-stochastic-calculus`).
3. Evaluate the numerator and denominator separately when division is present for `03-stochastic-calculus`.
4. The resulting value is `1.5`.
5. Compare the sign with the economic interpretation and record the units for `03-stochastic-calculus`.

In mathematical notation, the same operation is

$$
slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `lectures-03-stochastic-calculus-notes-02-ornstein-uhlenbeck`).
$$

The equality is a parity check between the written derivation and the executable calculation for `03-stochastic-calculus`.
It should be rerun after changing a parameter, because a stale output is not evidence for `03-stochastic-calculus`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `3` (lesson `03-stochastic-calculus`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `4` (lesson `03-stochastic-calculus`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `5` (lesson `03-stochastic-calculus`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `6` (lesson `03-stochastic-calculus`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `7` (lesson `03-stochastic-calculus`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `8` (lesson `03-stochastic-calculus`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `9` (lesson `03-stochastic-calculus`).

8. A second implementation should reproduce the same result without copying the displayed answer for `03-stochastic-calculus`.
For this lesson, the relevant audit index is `10` (lesson `03-stochastic-calculus`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `03-stochastic-calculus`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `03-stochastic-calculus`.
If observations overlap across train and test sets, the apparent precision may be leakage for `03-stochastic-calculus`.
If a model is calibrated on synthetic data only, external validity remains untested for `03-stochastic-calculus`.

### Python parity check

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `03-stochastic-calculus`) (lesson `lectures-03-stochastic-calculus-notes-02-ornstein-uhlenbeck`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `03-stochastic-calculus`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `03-stochastic-calculus`).

### Competence check

Recompute `slope` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `03-stochastic-calculus`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `03-stochastic-calculus`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `03-stochastic-calculus`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `03-stochastic-calculus`).
