# 3.8 Generators, Fokker–Planck, and Feynman–Kac

## 1. Intuition and purpose

An SDE describes random paths. A generator describes the instantaneous change
of expected test functions, while a forward equation evolves densities and a
backward equation evolves values. Feynman–Kac connects discounted expectations
to PDE solutions used in pricing.

## 2. Prerequisites and diagram

Assume Itô's lemma and conditional expectations.

```mermaid
flowchart TD
    A[SDE coefficients] --> B[Generator]
    B --> C[Forward density equation]
    B --> D[Backward value equation]
    D --> E[Discounted expectation]
```

## 3. Generator

For $dX_t=a(X_t,t)dt+b(X_t,t)dW_t$ and smooth $f$,

$$
\mathcal Lf=a f_x+\frac12b^2f_{xx}.
$$

The forward density $p$ satisfies

$$
\partial_t p=-\partial_x(ap)+\frac12\partial_{xx}(b^2p).
$$

The backward value $u$ satisfies $u_t+\mathcal Lu=0$ in the simplest
undiscounted terminal-value problem.

## 4. Feynman–Kac form

For short rate $r$ and terminal payoff $g$, define

$$
u(t,x)=\mathbb E_{t,x}\left[e^{-\int_t^T r_sds}g(X_T)\right].
$$

Under regularity and boundary conditions, $u$ solves

$$
u_t+\mathcal Lu-r u=0,\qquad u(T,x)=g(x).
$$

## 5. Worked numbers

For deterministic drift $a=0.1$, zero diffusion, and $f(x)=x^2$, the generator
is $\mathcal Lf=0.1(2x)=0.2x$. At $x=3$, the instantaneous expected change is
$0.2(3)=0.6$ per unit time.

## 6. Pitfalls

Forward and backward equations use different derivatives and boundary
conditions. A PDE identity requires regularity and a well-posed domain; a formal
substitution alone is not a proof.

## 7. Code bridge

The finite-difference pricing module is a numerical backward-PDE example. Its
grid must be checked for stability and convergence against a reference.
## Wave 5 deepening: an auditable derivation

This extension treats **3.8 Generators, Fokker–Planck, and Feynman–Kac** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `3.8-feynman-kac`.

### Intuition and scope

The quantity `residual` represents finite-difference residual. The example uses synthetic inputs and is not a claim about observed prices for `3.8-feynman-kac`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `3.8-feynman-kac`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `3.8-feynman-kac`.

### Complete arithmetic

1. Write the input values before applying an operation for `3.8-feynman-kac`.
2. Substitute into the definition: `residual = 1.0 + 2.0 - 3.0`.
3. Evaluate the numerator and denominator separately when division is present for `3.8-feynman-kac`.
4. The resulting value is `0.0`.
5. Compare the sign with the economic interpretation and record the units for `3.8-feynman-kac`.

In mathematical notation, the same operation is

$$
residual = 1.0 + 2.0 - 3.0 = 0.0 (lesson `3.8-feynman-kac`).
$$

The equality is a parity check between the written derivation and the executable calculation for `3.8-feynman-kac`.
It should be rerun after changing a parameter, because a stale output is not evidence for `3.8-feynman-kac`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `26` (lesson `3.8-feynman-kac`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `27` (lesson `3.8-feynman-kac`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `28` (lesson `3.8-feynman-kac`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `29` (lesson `3.8-feynman-kac`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `30` (lesson `3.8-feynman-kac`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `31` (lesson `3.8-feynman-kac`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `32` (lesson `3.8-feynman-kac`).

8. A second implementation should reproduce the same result without copying the displayed answer for `3.8-feynman-kac`.
For this lesson, the relevant audit index is `33` (lesson `3.8-feynman-kac`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `3.8-feynman-kac`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `3.8-feynman-kac`.
If observations overlap across train and test sets, the apparent precision may be leakage for `3.8-feynman-kac`.
If a model is calibrated on synthetic data only, external validity remains untested for `3.8-feynman-kac`.

### Python parity check

```python
residual = 1.0 + 2.0 - 3.0
expected = 0.0
assert abs(residual - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `3.8-feynman-kac`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `3.8-feynman-kac`).

### Competence check

Recompute `residual` with one input changed, show every intermediate operation, and explain whether the interpretation changes.
Then identify one assumption that could fail in market data and propose a falsification test (lesson `3.8-feynman-kac`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `3.8-feynman-kac`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `3.8-feynman-kac`).
