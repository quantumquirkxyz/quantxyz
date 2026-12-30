# 9.6 Leakage-safe validation

## Intuition

Financial observations are ordered in time. A validation procedure leaks when a
training observation contains information that would not have been available at
the prediction timestamp. A random shuffle can therefore produce an optimistic
score.

## Formal setup

Assume timestamps are strictly ordered and that a feature is available only at
or before its prediction timestamp.

Let $y_t$ be the target observed at time $t$, and let $X_t$ contain features
available no later than $t$. A one-step forecast must be a function of
$\mathcal F_t$, not of $y_{t+1}$ or later data. For predictions $\hat y_i$,

$$
\operatorname{MSE}=\frac{1}{m}\sum_{i=1}^{m}(y_i-\hat y_i)^2.
$$

Purging removes training observations whose label windows overlap the test
window; an embargo removes a gap after the test boundary.

## Worked example

Suppose a label uses the return from $t$ through $t+2$. A test observation at
$t=10$ uses prices through 12. Training labels starting at 9, 10, or 11 overlap
that information and must be purged. If the embargo is two periods, training
labels beginning at 13 and 14 are also excluded. The remaining training set is
then evaluated without using the future test window.

## Failure modes and bridge

Feature scaling, imputation, and feature selection must be fitted inside each
training fold. A high out-of-sample score is not evidence of an exploitable edge
until costs, capacity, multiple testing, and stability are addressed.
