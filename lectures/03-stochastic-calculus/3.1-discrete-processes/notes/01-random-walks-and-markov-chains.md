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

## Beginner bridge for 3.1 Random walks and Markov chains

The lesson on 3 1 random walks and markov chains asks which observable or state variable is being measured.
For 3 1 random walks and markov chains, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 3 1 random walks and markov chains should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 3 1 random walks and markov chains] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 3 1 random walks and markov chains, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 3 1 random walks and markov chains connected to the research question.

### Numerical bridge

For 3 1 random walks and markov chains, use a reference input of 5 units and a perturbed input of 6 units.
The absolute change for 3 1 random walks and markov chains is one unit, while the relative change is $1/5=0.2000$.
For 3 1 random walks and markov chains, this distinction matters whenever scale or units affect interpretation.

For 3 1 random walks and markov chains, the hand calculation is

$$
\Delta x=(6)-5=1.
$$

For 3 1 random walks and markov chains, the limiting case is obtained by setting the perturbation to zero.
The expected output for 3 1 random walks and markov chains is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 3 1 random walks and markov chains, record the sampling frequency and timezone before calculating.
For 3 1 random walks and markov chains, record whether observations are synthetic, historical, or live.
For 3 1 random walks and markov chains, state whether parameters are known, estimated, or calibrated.
For 3 1 random walks and markov chains, state which data were available at the decision timestamp.
For 3 1 random walks and markov chains, declare the currency, unit scale, and annualization convention.
For 3 1 random walks and markov chains, distinguish a conditional model statement from an empirical claim.
For 3 1 random walks and markov chains, write the boundary case that should be true at zero exposure.
For 3 1 random walks and markov chains, write the perturbation whose direction has a known interpretation.
For 3 1 random walks and markov chains, store the configuration and random seed when randomness is used.
For 3 1 random walks and markov chains, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 3 1 random walks and markov chains | Failure signal | 3 1 random walks and markov chains |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 3 1 random walks and markov chains |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 3 1 random walks and markov chains |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 3 1 random walks and markov chains |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 3 1 random walks and markov chains |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 3 1 random walks and markov chains |

### Implementation bridge

For 3 1 random walks and markov chains, connect the equation to the matching function under `src/quantxyz/`.
For 3 1 random walks and markov chains, test one analytical value and one invalid input. For 3 1 random walks and markov chains, compare
the library output with an independently written reference, not a copied expression.
For 3 1 random walks and markov chains, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 3 1 random walks and markov chains, a plausible result can still fail because the sample was revised after
the decision time. For 3 1 random walks and markov chains, dependence can invalidate an independent-error
formula. For 3 1 random walks and markov chains, omitted fees or constraints can reverse an economic conclusion.
For 3 1 random walks and markov chains, a calibrated parameter can fit the sample while failing out of sample.
For 3 1 random walks and markov chains, synthetic data can verify a code path but cannot prove a market edge.
For 3 1 random walks and markov chains, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 3 1 random walks and markov chains, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 3 1 random walks and markov chains, recompute the example after increasing the reference input by 10%.
For 3 1 random walks and markov chains, explain whether the absolute and relative conclusions agree. For
3 1 random walks and markov chains, add a test for the zero-input boundary and one test for a non-finite value.
For 3 1 random walks and markov chains, finish with one sentence describing what this note does not prove.

## Additional worked checks for 3.1 Random walks and Markov chains

For 3 1 random walks and markov chains, calculate the output with the reference input and write the unit beside the result.
For 3 1 random walks and markov chains, repeat the calculation after increasing the first input by one percent.
For 3 1 random walks and markov chains, compare the absolute response with the response measured in relative units.
For 3 1 random walks and markov chains, identify the parameter that controls scale and the parameter that controls direction.
For 3 1 random walks and markov chains, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 3 1 random walks and markov chains, verify that the data timestamp precedes the decision timestamp.
For 3 1 random walks and markov chains, test a zero-exposure case and record the expected limiting value.
For 3 1 random walks and markov chains, test a negative or invalid input and require an explicit failure.
For 3 1 random walks and markov chains, inspect whether rounding changes the sign of the final quantity.
For 3 1 random walks and markov chains, preserve the unrounded intermediate value in the notebook output.
For 3 1 random walks and markov chains, compare the implementation with a second independently written calculation.
For 3 1 random walks and markov chains, report the tolerance before comparing floating-point values.
For 3 1 random walks and markov chains, record the random seed only when a random draw is actually used.
For 3 1 random walks and markov chains, document the sample frequency and timezone in the experiment metadata.
For 3 1 random walks and markov chains, distinguish a model assumption from a fact observed in data.
For 3 1 random walks and markov chains, explain which failure mode would make the formula economically misleading.
For 3 1 random walks and markov chains, add a sensitivity row for a small positive perturbation.
For 3 1 random walks and markov chains, add a sensitivity row for a small negative perturbation.
For 3 1 random walks and markov chains, verify that units remain consistent after annualization or rescaling.
For 3 1 random walks and markov chains, state whether dependence between observations changes the uncertainty calculation.
For 3 1 random walks and markov chains, identify a possible look-ahead path and the timestamp check that blocks it.
For 3 1 random walks and markov chains, identify a possible survivorship path and the universe check that blocks it.
For 3 1 random walks and markov chains, state what synthetic data can test and what it cannot establish.
For 3 1 random walks and markov chains, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 3 1 random walks and markov chains, write one unit test for a known analytical value.
For 3 1 random walks and markov chains, write one invariant test for a boundary or conservation relationship.
For 3 1 random walks and markov chains, write one negative test for malformed input.
For 3 1 random walks and markov chains, store the configuration hash beside the output artifact.
For 3 1 random walks and markov chains, reproduce the calculation from a clean checkout before interpreting it.
For 3 1 random walks and markov chains, finish by stating the evidence threshold required for a stronger claim.
