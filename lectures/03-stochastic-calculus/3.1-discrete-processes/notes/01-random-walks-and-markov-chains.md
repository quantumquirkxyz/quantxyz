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
[3.2 martingales](../../3.2-martingales/notes/01-discrete-martingales.md).
