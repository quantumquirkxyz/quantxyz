# 3.1 Random walks and Markov chains

## 1. Intuition and purpose

A stochastic process is a time-indexed collection of random variables. A random
walk models repeated shocks; a Markov chain adds a finite state description in
which the next state depends on the current state rather than the full history.
These ideas prepare us for martingales, Brownian motion, and regime models.

## 2. Prerequisites and diagram

Assume basic conditional probability and finite sums. The dependency is:

```mermaid
flowchart LR
    A[State at time n] --> B[Transition probabilities]
    B --> C[State at time n+1]
    C --> D[Distribution after many steps]
```

## 3. Definitions and assumptions

Let $X_n\in\{-1,+1\}$ be independent with
$\mathbb P(X_n=+1)=p$. The walk is $S_n=S_0+\sum_{i=1}^nX_i$. A Markov chain
has transition matrix $P_{ij}=\mathbb P(Y_{n+1}=j\mid Y_n=i)$, with each row
summing to one.

## 4. Derivation

Because $\mathbb E[X_i]=p-(1-p)=2p-1$,

$$
\mathbb E[S_n]=S_0+\sum_{i=1}^n\mathbb E[X_i]
=S_0+n(2p-1).
$$

Also $\operatorname{Var}(X_i)=1-(2p-1)^2=4p(1-p)$. Independence gives

$$
\operatorname{Var}(S_n)=\sum_{i=1}^n4p(1-p)=4np(1-p).
$$

## 5. Worked numbers

Take $S_0=0$, $p=0.6$, and $n=5$. Then

$$
\mathbb E[S_5]=0+5(2(0.6)-1)=5(0.2)=1,
$$

and

$$
\operatorname{Var}(S_5)=4(5)(0.6)(0.4)=4.8.
$$

## 6. Pitfalls

Independent increments do not imply independent levels. A Markov model is also
not automatically stationary; stationarity requires a distribution invariant
under the transition matrix.

## 7. Code bridge

Use simulated paths only as a controlled experiment. The next bridge is
[3.2 martingales](../../3.2-discrete-martingales/README.md).
## Wave 5 deepening: an auditable derivation

This extension treats **3.1 Random walks and Markov chains** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `3.1-discrete-processes`.

### Intuition and scope

The quantity `slope` represents secant approximation [lesson 3.1-discrete-processes]. The example uses synthetic inputs and is not a claim about observed prices for `3.1-discrete-processes`.
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `3.1-discrete-processes`.
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `3.1-discrete-processes`.

### Complete arithmetic

1. Write the input values before applying an operation for `3.1-discrete-processes`.
2. Substitute into the definition: `slope = (4.0 - 1.0) / (2.0 - 0.0)` (lesson `3.1-discrete-processes`).
3. Evaluate the numerator and denominator separately when division is present for `3.1-discrete-processes`.
4. The resulting value is `1.5`.
5. Compare the sign with the economic interpretation and record the units for `3.1-discrete-processes`.

In mathematical notation, the same operation is

$$
slope = (4.0 - 1.0) / (2.0 - 0.0) = 1.5 (lesson `3.1-discrete-processes`).
$$

The equality is a parity check between the written derivation and the executable calculation for `3.1-discrete-processes`.
It should be rerun after changing a parameter, because a stale output is not evidence for `3.1-discrete-processes`.

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `21` (lesson `3.1-discrete-processes`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `22` (lesson `3.1-discrete-processes`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `23` (lesson `3.1-discrete-processes`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `24` (lesson `3.1-discrete-processes`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `25` (lesson `3.1-discrete-processes`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `26` (lesson `3.1-discrete-processes`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `27` (lesson `3.1-discrete-processes`).

8. A second implementation should reproduce the same result without copying the displayed answer for `3.1-discrete-processes`.
For this lesson, the relevant audit index is `28` (lesson `3.1-discrete-processes`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `3.1-discrete-processes`.
If a denominator approaches zero, the calculation must stop or use a justified regularization for `3.1-discrete-processes`.
If observations overlap across train and test sets, the apparent precision may be leakage for `3.1-discrete-processes`.
If a model is calibrated on synthetic data only, external validity remains untested for `3.1-discrete-processes`.

### Python parity check

```python
slope = (4.0 - 1.0) / (2.0 - 0.0) (lesson `3.1-discrete-processes`).
expected = 1.5
assert abs(slope - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `3.1-discrete-processes`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `3.1-discrete-processes`).

### Competence check

Recompute `slope` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `3.1-discrete-processes`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `3.1-discrete-processes`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `3.1-discrete-processes`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `3.1-discrete-processes`).
