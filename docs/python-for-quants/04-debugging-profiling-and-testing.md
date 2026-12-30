# Debugging, profiling, and testing

Reproduce the smallest failure, inspect inputs and units, state the invariant,
fix the implementation, and retain the regression test. A stack trace tells
where execution stopped; an invariant tells what was mathematically wrong.

## Parametrized tests

~~~python
@pytest.mark.parametrize("maturity", [0.0, 0.5, 1.0, 5.0])
def test_discount_boundary(maturity: float) -> None:
    curve = FlatDiscountCurve(rate=0.03)
    assert curve.discount_factor(maturity) == pytest.approx(np.exp(-0.03 * maturity))
~~~

Property-style tests are stronger: an AMM swap should not decrease its
constant-product invariant when fees remain in the pool, and call/put Greek
parity should hold over valid inputs.

## Finite-difference checks

For a differentiable price $V(S)$, compare analytic delta to

$$
\Delta_{FD}=\frac{V(S+h)-V(S-h)}{2h}.
$$

Vary $h$: a very large value has truncation error, while a very small value has
roundoff error. Agreement is evidence, not proof, of the formula.

## Profiling

Use timeit for a small expression and cProfile for a workflow. Optimize only
after a correct baseline exists. Eliminating future-data leakage is more
valuable than making a leaked backtest run faster.

## Competence check

Break a test intentionally, read the assertion as a mathematical statement,
profile a vectorized calculation, and classify the bottleneck as Python
dispatch, memory allocation, numerical solver work, or I/O.
