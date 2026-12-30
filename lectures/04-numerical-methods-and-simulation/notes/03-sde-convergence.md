# SDE Discretization and Convergence

## Intuition and assumptions

An SDE has infinitely many possible paths, but a computer sees a finite grid.
Euler--Maruyama and Milstein approximate each transition. A strong experiment
must use the same Brownian increments for the approximation and exact reference;
otherwise it measures different randomness rather than discretization error.

## Formal error

For terminal time $T$ and shared noise,

$$
e_{\mathrm{strong}}(\Delta t)=
\left(\mathbb{E}\left[|S_T^{\Delta t}-S_T|^2\right]\right)^{1/2}.
$$

If $e(\Delta t)\approx C(\Delta t)^p$, a regression of $\log(e)$ on
$\log(\Delta t)$ estimates $p$.

## Complete numerical interpretation

Suppose halving the step produces errors $0.0800$ and $0.0283$. Their ratio is
$0.0800/0.0283=2.8269$. The implied order is

$$
p=\frac{\ln(2.8269)}{\ln(2)}=1.4999\approx1.5.
$$

This is an estimate from two measurements; it is not a proof of an asymptotic
order. The implementation uses exact GBM grid transitions and shared random
numbers, then asserts the expected qualitative ordering in tests.
