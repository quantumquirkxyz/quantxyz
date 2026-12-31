# 9.6 Purged Validation, Embargo, and Meta-Labeling

## Intuition

A label beginning at $t_0$ can consume information until $t_1$. Row order alone cannot detect leakage: a training label may start before a test label but finish during the test interval. Purging removes overlapping training events; embargo removes events that begin immediately after the test window.

## Formal rule

Represent every event as a half-open interval $[t_{0i},t_{1i})$. For a test set $T$, define

$$
t_0^T=\min_{j\in T}t_{0j},
\qquad
t_1^T=\max_{j\in T}t_{1j}.
$$

A training event $i$ is excluded when

$$
t_{0i}<t_1^T
\quad\text{and}\quad
t_{1i}>t_0^T,
$$

because the intervals overlap. With embargo width $h$, also exclude

$$
t_1^T\le t_{0i}<t_1^T+h.
$$

Each displayed equation is isolated on its own Markdown block so the rendered
lecture preserves the mathematical structure.

## Complete overlap table

Take test row 2 with interval $[4,5)$, embargo $h=1$, and events:

| row | interval | overlaps test? | starts in embargo $[5,6)$? | training decision |
|---:|:---:|:---:|:---:|:---:|
| 0 | $[0,2)$ | no | no | keep |
| 1 | $[2,6)$ | yes, because $2<5$ and $6>4$ | no | purge |
| 2 | $[4,5)$ | test row | no | test only |
| 3 | $[5,9)$ | no under half-open overlap | yes | embargo |
| 4 | $[8,11)$ | no | no | keep |
| 5 | $[10,13)$ | no | no | keep |

The resulting training rows are $0,4,5$. This table shows why removing only rows adjacent to the test fold is insufficient.

## Uniqueness weights

If $c(t)$ is the number of active labels, define

$$
u_i=\frac{1}{t_{1i}-t_{0i}}
\int_{t_{0i}}^{t_{1i}}\frac{1}{c(t)}\,dt.
$$

For events $[0,3),[1,4),[3,5)$, event 0 has concurrency 1 on $[0,1)$ and 2 on $[1,3)$:

$$
u_0=\frac{1(1)+2(1/2)}{3}=\frac23.
$$

Event 2 has concurrency 2 on $[3,4)$ and 1 on $[4,5)$:

$$
u_2=\frac{1(1/2)+1(1)}{2}=\frac34.
$$

## Meta-labeling

A primary model proposes a side $s_i\in\{-1,+1\}$. A secondary model estimates $p_i=P(\text{primary side is correct}\mid X_i)$. The trade decision must be defined before evaluation, for example take the primary side only when $p_i\ge0.6$. The secondary model must be trained with the same point-in-time and purging rules.

## Python parity check

~~~python
from quantxyz.ml.purged_cv import purged_train_indices, uniqueness_weights

assert purged_train_indices([0, 2, 4, 5, 8, 10], [2, 6, 5, 9, 11, 13], [2], 1) == [0, 4, 5]
assert uniqueness_weights([0, 1, 3], [3, 4, 5])[0] == 2 / 3
~~~

## Competence check

Change the test interval to $[4,7)$ and redraw the table. Which events are removed by overlap and which only by embargo?

## Worked meta-labeling example

Suppose a primary directional model produces five signals. The secondary model
estimates the probability that each primary signal is correct. We choose the
position only when the estimate is at least $0.60$.

| Signal | Primary side | Realized side | Secondary probability | Accepted? |
|---:|---:|---:|---:|---|
| 1 | +1 | +1 | 0.82 | yes |
| 2 | +1 | -1 | 0.71 | yes |
| 3 | -1 | -1 | 0.58 | no |
| 4 | -1 | -1 | 0.66 | yes |
| 5 | +1 | +1 | 0.63 | yes |

The selected set is $\{1,2,4,5\}$. It contains three correct decisions and one
incorrect decision. Therefore

$$
\text{precision}=\frac{3}{4}=0.75.
$$

There are four correct signals in the full table, and the selector retained
three of them, so recall is also $3/4=0.75$. The harmonic mean is

$$
F_1=2\frac{0.75\times0.75}{0.75+0.75}=0.75.
$$

These metrics describe classification behavior, not trading profitability. A
selected signal can still lose more money than several smaller winners make.
Economic evaluation must multiply the accepted side by realized return and
subtract fees and slippage.

## Position sizing from calibrated probability

Let a primary signal have payoff $+1$ when correct and $-1$ when wrong. A
probability estimate $p=0.70$ gives expected payoff

$$
\mathbb{E}[R\mid p]=p(1)+(1-p)(-1)=2p-1=0.40.
$$

If the risk budget permits a maximum fraction $0.25$ and the strategy uses a
linear confidence rule, the proposed fraction is

$$
w=0.25(2p-1)=0.25\times0.40=0.10.
$$

The rule is a modelling choice, not a theorem. It must be clipped to the risk
limit, stress-tested under probability miscalibration, and compared with a
constant-size baseline. If the true probability is $0.55$ rather than $0.70$,
the expected payoff falls to $0.10$ while the proposed size is unchanged.

## Purging and embargo as an algorithm

For each candidate training event $i$, retain it only if its half-open label
interval does not overlap the test interval:

$$
[t_{0i},t_{1i})\cap[t_0^{\text{test}},t_1^{\text{test}})=\varnothing.
$$

After purging, remove events whose start time lies in the embargo interval

$$
[t_1^{\text{test}},t_1^{\text{test}}+\delta),
$$

where $\delta$ is a fraction of the training span or a domain-specific window.
The choice must be recorded before inspecting test performance.

The implementation should validate that every start time is no later than its
end time, test indices are unique, and returned training indices are sorted and
disjoint from the test indices. A zero-overlap assertion is a real leakage
invariant: if it fails, the split cannot be used for model evaluation.

## Limitations and falsification

Purging does not solve leakage caused by revised fundamentals, survivorship,
future availability timestamps, or a feature pipeline fitted on the whole
sample. Embargo does not create independent observations when the market has
long memory. Meta-labeling does not create an edge when the primary model has no
signal. Falsify the workflow with an overlapping fixture, an availability-time
shift, and a permutation test whose labels are unrelated to the features.

## Code bridge

The canonical implementation is `src/quantxyz/ml/purged_cv.py`. Use its event
interval representation rather than deleting a fixed number of neighboring
rows, because the correct exclusion width depends on each label horizon. The
notebook should report exact intervals, selected indices, uniqueness weights,
random seed, and configuration hash beside every result.
