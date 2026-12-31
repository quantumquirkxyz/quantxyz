# Geometric Brownian Motion: Derivation, Discretization, and Error

## 1. Intuition and quantitative-finance purpose

Geometric Brownian motion (GBM) is a model for a strictly positive state whose
percentage changes have a deterministic average component and a random component.
The adjective *geometric* matters: the random shock is proportional to the
current level. A $1\%$ shock therefore has a larger currency effect when the
asset is worth $200 than when it is worth $20.

GBM is useful as a controlled laboratory. It gives us an exact solution, so we
can test Euler--Maruyama, Milstein, Monte Carlo estimators, and convergence
diagnostics against a known answer. It is a modelling assumption, not a claim
that traded prices have constant drift and volatility.

## 2. Prerequisites and concept diagram

You need exponential and logarithmic functions, a standard normal random
variable, and the Itô rules $(dW_t)^2=dt$, $dt\,dW_t=0$, and $(dt)^2=0$.

```mermaid
flowchart TD
    A[Standard normal shock] --> B[Brownian increment]
    B --> C[GBM exact transition]
    C --> D[Euler or Milstein approximation]
    D --> E[Error and convergence diagnostic]
```

## 3. Definitions, notation, and assumptions

| Symbol | Meaning | Units or restriction |
|---|---|---|
| $S_t$ | state or asset price at time $t$ | currency; $S_0>0$ |
| $\mu$ | arithmetic drift rate | inverse time |
| $\sigma$ | volatility rate | inverse square-root time; $\sigma\geq 0$ |
| $W_t$ | standard Brownian motion | $W_0=0$, $W_t-W_s\sim N(0,t-s)$ |
| $\Delta t$ | grid interval | positive time |
| $Z_n$ | independent standard normal shock | $Z_n\sim N(0,1)$ |

The model is

$$

dS_t=\mu S_t\,dt+\sigma S_t\,dW_t, \qquad S_0>0.

$$

We assume constant parameters, continuous trading time, no jumps, no
transaction costs, and shocks independent of the past. Those assumptions make
the mathematics transparent but limit the model's empirical realism.

## 4. Exact solution, with every algebraic step

Set $f(s)=\ln(s)$. Then

$$

f'(s)=\frac{1}{s}, \qquad f''(s)=-\frac{1}{s^2}.

$$

Itô's lemma gives

$$

d\ln(S_t)=f'(S_t)\,dS_t+\frac{1}{2}f''(S_t)(dS_t)^2.

$$

Substitute the GBM differential:

$$

d\ln(S_t)=\frac{1}{S_t}(\mu S_t\,dt+\sigma S_t\,dW_t)
-\frac{1}{2S_t^2}(dS_t)^2.

$$

The only second-order term that survives is the Brownian term:

$$

(dS_t)^2=(\sigma S_t\,dW_t)^2
=\sigma^2S_t^2(dW_t)^2
=\sigma^2S_t^2\,dt.

$$

Therefore

$$

d\ln(S_t)=\mu\,dt+\sigma\,dW_t-\frac{1}{2}\sigma^2\,dt
=\left(\mu-\frac{1}{2}\sigma^2\right)\,dt+\sigma\,dW_t.

$$

Integrating from $0$ to $t$ gives

$$

\ln(S_t)-\ln(S_0)=\left(\mu-\frac{1}{2}\sigma^2\right)t+\sigma W_t.

$$

Exponentiating both sides yields the exact grid-point solution:

$$

\boxed{S_t=S_0\exp\left[\left(\mu-\frac{1}{2}\sigma^2\right)t+\sigma W_t\right]}.

$$

The term $-\frac{1}{2}\sigma^2$ is the Itô correction. It appears because
the logarithm is curved and Brownian motion has non-zero quadratic variation.

## 5. Worked numerical example: exact transition

Take $S_0=100$, $\mu=0.05$, $\sigma=0.20$, $\Delta t=0.25$, and draw
$Z_0=1.00$. First compute the Brownian increment:

$$

\Delta W_0=\sqrt{\Delta t}Z_0=\sqrt{0.25}(1.00)=0.50.

$$

Next compute the drift correction:

$$

\mu-\frac{1}{2}\sigma^2
=0.05-\frac{1}{2}(0.20)^2
=0.05-0.02=0.03.

$$

The exponent is

$$

0.03(0.25)+0.20(0.50)=0.0075+0.1000=0.1075.

$$

Finally,

$$

S_{0.25}=100e^{0.1075}=111.3492587859.

$$

The Python verification is:

```python
import math

S0, mu, sigma, dt, z = 100.0, 0.05, 0.20, 0.25, 1.0
dW = math.sqrt(dt) * z
exponent = (mu - 0.5 * sigma**2) * dt + sigma * dW
exact = S0 * math.exp(exponent)
assert math.isclose(dW, 0.5, rel_tol=0.0, abs_tol=1e-15)
assert math.isclose(exact, 111.3492587859, rel_tol=0.0, abs_tol=1e-10)
```

## 6. Euler--Maruyama and Milstein, with the same shock

Euler--Maruyama freezes both coefficients at the left endpoint:

$$

S_{n+1}^{E}=S_n^E+\mu S_n^E\Delta t+\sigma S_n^E\Delta W_n.

$$

For the numerical values above, the three terms are

$$

\mu S_0\Delta t=0.05(100)(0.25)=1.25,

$$

$$

\sigma S_0\Delta W_0=0.20(100)(0.50)=10.00,

$$

so

$$

S_1^E=100+1.25+10.00=111.25.

$$

Milstein adds the first derivative of the diffusion coefficient. Since
$b(s)=\sigma s$ and $b'(s)=\sigma$,

$$

S_{n+1}^{M}=S_n^M+\mu S_n^M\Delta t+\sigma S_n^M\Delta W_n
+\frac{1}{2}\sigma^2S_n^M\left((\Delta W_n)^2-\Delta t\right).

$$

The correction is

$$

\frac{1}{2}(0.20)^2(100)\left((0.50)^2-0.25\right)
=0.02(0.25-0.25)=0.

$$

Thus $S_1^M=111.25$ for this particular shock. The exact transition is
$111.3492587859$, so both one-step approximations have absolute error
$0.0992587859$ here. Equality of the two approximations in this example is a
numerical coincidence, not a general identity.

## 7. Strong and weak error

For a shared Brownian path, strong error measures pathwise accuracy:

$$

e_{\mathrm{strong}}(\Delta t)
=\left(\mathbb{E}\left[\left|S_T^{\Delta t}-S_T\right|^2\right]\right)^{1/2}.

$$

Weak error measures the error of an expectation of a test function $g$:

$$

e_{\mathrm{weak}}(\Delta t)
=\left|\mathbb{E}[g(S_T^{\Delta t})]-\mathbb{E}[g(S_T)]\right|.

$$

If $e(\Delta t)\approx C(\Delta t)^p$, then

$$

\log(e)\approx \log(C)+p\log(\Delta t).

$$

The slope of a log--log error plot estimates $p$. A finite simulation estimates
this slope with sampling noise, so it is evidence about an implementation under
the specified synthetic model, not a theorem proved by one plot.

## 8. Antithetic Monte Carlo

For payoff $g(S_T)$, generate paired standard-normal vectors $Z_i$ and $-Z_i$:

$$

Y_i^+=g(S_T(Z_i)), \qquad Y_i^-=g(S_T(-Z_i)).

$$

The paired estimator is

$$

\widehat{V}_{\mathrm{anti}}
=\frac{1}{M}\sum_{i=1}^{M}\frac{Y_i^++Y_i^-}{2}.

$$

Each marginal has the same distribution as the original payoff, so the
expectation target is preserved. Variance reduction requires the pair average
to have lower variance and must be measured; it is not automatic for every
nonlinear payoff and every discretization.

## 9. Pitfalls and bridge to code

- Do not write $S_t=S_0e^{\mu t+\sigma W_t}$: it omits the Itô correction.
- Do not confuse arithmetic drift $\mu$ with the mean log-return drift
  $\mu-\frac{1}{2}\sigma^2$.
- Euler--Maruyama can become negative for a sufficiently large step; exact GBM
  remains positive when $S_0>0$.
- Reuse the same Brownian increments when comparing strong errors.
- Synthetic convergence does not establish a live trading edge.

The implementation is in
[`src/quantxyz/stochastic/processes.py`](../../../src/quantxyz/stochastic/processes.py)
and
[`src/quantxyz/stochastic/discretization.py`](../../../src/quantxyz/stochastic/discretization.py).
The executed companion notebook is
[`notebooks/01-gbm-euler-milstein.ipynb`](../notebooks/01-gbm-euler-milstein.ipynb).

## Sources

See [references.md](../references.md).
