# NumPy vectorization and numerical stability

For returns $r_i=(P_i/P_{i-1})-1$, a Python loop performs one interpreter
dispatch per observation. NumPy stores homogeneous values contiguously and
applies the operation in compiled loops:

~~~python
prices = np.asarray(prices, dtype=float)
returns = prices[1:] / prices[:-1] - 1.0
~~~

Vectorization makes the code resemble the mathematics, but broadcasting can
still align arrays with a surprising shape. Assert expected shapes and
finiteness at the boundary.

## Stable log-sum-exp

Directly evaluating $\log\sum_i e^{x_i}$ overflows for large values. Let
$m=\max_i x_i$:

$$
\log\sum_i e^{x_i}=m+\log\sum_i e^{x_i-m}.
$$

The shifted exponentials are bounded by one. This is the numerical analogue of
factoring out a dominant term in an asymptotic calculation.

~~~python
def logsumexp(values: np.ndarray) -> float:
    values = np.asarray(values, dtype=float)
    if values.size == 0 or not np.isfinite(values).all():
        raise ValueError("values must be a non-empty finite array")
    maximum = np.max(values)
    return float(maximum + np.log(np.exp(values - maximum).sum()))
~~~

Binary floating point cannot usually represent decimal fractions exactly.
Cancellation is more dangerous: subtracting two large, nearly equal prices can
erase significant digits. Use stable rearrangements, preselected tolerances, and
finiteness checks. Never round intermediates to make a test pass.

## Competence check

Benchmark a loop and a vectorized square on one million values with timeit.
Evaluate direct and shifted log-sum-exp on [1000,1001] and explain why only one
remains finite.
