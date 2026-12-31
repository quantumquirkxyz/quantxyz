# Ornstein–Uhlenbeck dynamics

## 1. Intuition and quantitative-finance purpose

An Ornstein–Uhlenbeck (OU) process is a continuous-time model that is pulled
toward a long-run level. The pull is useful for teaching short-rate models,
spread trading, and mean-reverting state variables. It is a model assumption,
not evidence that a traded spread must revert in the future.

## 2. Prerequisites and assumptions

Study mean reversion under the synthetic SDE

$$

dX_t=\kappa(\theta-X_t)\,dt+\sigma dW_t,

$$

where $\kappa>0$, $\sigma>0$, and $W_t$ is standard Brownian motion. The
coefficients are constant, the Brownian increments are independent, and the
initial value $X_0$ is fixed. The process is Gaussian because the solution is a
constant plus a linear stochastic integral.

## 3. Exact solution and notation

Rewrite the SDE as

$$

dX_t+\kappa X_t\,dt=\kappa\theta\,dt+\sigma\,dW_t.

$$

Multiplying by $e^{\kappa t}$ and applying the product rule gives

$$

d\left(e^{\kappa t}X_t\right)=\kappa\theta e^{\kappa t}\,dt+\sigma e^{\kappa t}\,dW_t.

$$

Integrating from $0$ to $t$ and multiplying by $e^{-\kappa t}$ yields

$$

X_t=\theta+(X_0-\theta)e^{-\kappa t}
+\sigma\int_0^t e^{-\kappa(t-s)}\,dW_s.

$$

The stochastic integral has zero mean. By Itô isometry,

$$

\begin{aligned}
\mathrm{Var}(X_t\mid X_0)
&=\sigma^2\int_0^t e^{-2\kappa(t-s)}\,ds\\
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

## Beginner bridge for Ornstein–Uhlenbeck dynamics

The lesson on ornstein uhlenbeck dynamics asks which observable or state variable is being measured.
For ornstein uhlenbeck dynamics, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of ornstein uhlenbeck dynamics should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for ornstein uhlenbeck dynamics] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For ornstein uhlenbeck dynamics, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for ornstein uhlenbeck dynamics connected to the research question.

### Numerical bridge

For ornstein uhlenbeck dynamics, use a reference input of 4 units and a perturbed input of 5 units.
The absolute change for ornstein uhlenbeck dynamics is one unit, while the relative change is $1/4=0.2500$.
For ornstein uhlenbeck dynamics, this distinction matters whenever scale or units affect interpretation.

For ornstein uhlenbeck dynamics, the hand calculation is

$$

\Delta x=(5)-4=1.

$$

For ornstein uhlenbeck dynamics, the limiting case is obtained by setting the perturbation to zero.
The expected output for ornstein uhlenbeck dynamics is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For ornstein uhlenbeck dynamics, record the sampling frequency and timezone before calculating.
For ornstein uhlenbeck dynamics, record whether observations are synthetic, historical, or live.
For ornstein uhlenbeck dynamics, state whether parameters are known, estimated, or calibrated.
For ornstein uhlenbeck dynamics, state which data were available at the decision timestamp.
For ornstein uhlenbeck dynamics, declare the currency, unit scale, and annualization convention.
For ornstein uhlenbeck dynamics, distinguish a conditional model statement from an empirical claim.
For ornstein uhlenbeck dynamics, write the boundary case that should be true at zero exposure.
For ornstein uhlenbeck dynamics, write the perturbation whose direction has a known interpretation.
For ornstein uhlenbeck dynamics, store the configuration and random seed when randomness is used.
For ornstein uhlenbeck dynamics, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for ornstein uhlenbeck dynamics | Failure signal | ornstein uhlenbeck dynamics |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | ornstein uhlenbeck dynamics |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | ornstein uhlenbeck dynamics |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | ornstein uhlenbeck dynamics |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | ornstein uhlenbeck dynamics |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | ornstein uhlenbeck dynamics |

### Implementation bridge

For ornstein uhlenbeck dynamics, connect the equation to the matching function under `src/quantxyz/`.
For ornstein uhlenbeck dynamics, test one analytical value and one invalid input. For ornstein uhlenbeck dynamics, compare
the library output with an independently written reference, not a copied expression.
For ornstein uhlenbeck dynamics, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For ornstein uhlenbeck dynamics, a plausible result can still fail because the sample was revised after
the decision time. For ornstein uhlenbeck dynamics, dependence can invalidate an independent-error
formula. For ornstein uhlenbeck dynamics, omitted fees or constraints can reverse an economic conclusion.
For ornstein uhlenbeck dynamics, a calibrated parameter can fit the sample while failing out of sample.
For ornstein uhlenbeck dynamics, synthetic data can verify a code path but cannot prove a market edge.
For ornstein uhlenbeck dynamics, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For ornstein uhlenbeck dynamics, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For ornstein uhlenbeck dynamics, recompute the example after increasing the reference input by 10%.
For ornstein uhlenbeck dynamics, explain whether the absolute and relative conclusions agree. For
ornstein uhlenbeck dynamics, add a test for the zero-input boundary and one test for a non-finite value.
For ornstein uhlenbeck dynamics, finish with one sentence describing what this note does not prove.
