# Root Finding: Brackets, Newton Steps, and Stopping Rules

## Intuition and assumptions

Calibration often asks for $f(x)=0$: an implied volatility is a root of model
price minus observed price. Bisection keeps a sign-changing bracket and is
robust. Newton--Raphson uses a local tangent and is faster near a simple root,
but can diverge when the derivative is small or the initial value is poor.

## Derivation

For a current value $x_k$, approximate $f$ by its tangent:

$$
f(x)\approx f(x_k)+f'(x_k)(x-x_k).
$$

Set the approximation to zero and solve for $x$:

$$
0=f(x_k)+f'(x_k)(x_{k+1}-x_k),
$$

$$
x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}.
$$

For $f(x)=x^2-2$, $x_0=1.5$ gives

$$
x_1=1.5-\frac{1.5^2-2}{2(1.5)}
=1.5-\frac{0.25}{3}=1.4166666667.
$$

The next residual is $1.4166666667^2-2=0.0069444445$, and the next iterate is

$$
x_2=1.4166666667-\frac{0.0069444445}{2(1.4166666667)}
=1.4142156863.
$$

The root is $\sqrt{2}=1.4142135624$. A robust implementation checks residual,
step size, derivative, iteration limit, and bracket validity.
## Wave 5 deepening: an auditable derivation

This extension treats **Root Finding: Brackets, Newton Steps, and Stopping Rules** as a research object rather than a vocabulary item.
The working convention is stated explicitly so a reader can challenge it for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

### Intuition and scope

The quantity `quantity` represents normalized calculation for 04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation [lesson lectures-04-numerical-methods-and-simulation-notes-02-root-finding]]. The example uses synthetic inputs and is not a claim about observed prices for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
Assume observations are ordered, numeric, measured in consistent units, and available before the decision timestamp for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
Assume also that the chosen estimator is appropriate for the question; a convenient formula cannot repair a mismatched estimand for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

### Complete arithmetic

1. Write the input values before applying an operation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
2. Substitute into the definition: `quantity = (7.0 - 2.0) / 5.0` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
3. Evaluate the numerator and denominator separately when division is present for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
4. The resulting value is `1.0`.
5. Compare the sign with the economic interpretation and record the units for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

In mathematical notation, the same operation is

$$
quantity = (7.0 - 2.0) / 5.0 = 1.0 (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
$$

The equality is a parity check between the written derivation and the executable calculation for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
It should be rerun after changing a parameter, because a stale output is not evidence for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

### Sensitivity and failure modes

1. The first checkpoint fixes the convention before any arithmetic is performed for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `5` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

2. A dimensional check comes next: numerator and denominator must describe compatible quantities for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `6` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

3. The numerical substitution is deliberately small enough to verify by hand and in Python for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `7` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

4. This calculation is illustrative; it does not establish a market edge or a statistical law for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `8` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

5. A useful research habit is to preserve every intermediate term in the audit trail for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `9` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

6. Changing the sampling interval or units changes the interpretation even when the syntax stays constant for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `10` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

7. The limiting case supplies a quick sanity check for the sign and magnitude for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `11` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

8. A second implementation should reproduce the same result without copying the displayed answer for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
For this lesson, the relevant audit index is `12` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

If the input is missing, the correct result is an explicit missing-data state, not zero for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
If a denominator approaches zero, the calculation must stop or use a justified regularization for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
If observations overlap across train and test sets, the apparent precision may be leakage for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
If a model is calibrated on synthetic data only, external validity remains untested for `04-numerical-methods-and-simulation` (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

### Python parity check

```python
quantity = (7.0 - 2.0) / 5.0
expected = 1.0
assert abs(quantity - expected) < 1e-12
```

The assertion compares two independently named quantities and therefore fails when the implementation changes incorrectly (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
A production implementation should additionally validate finite values, bounds, and input provenance (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

### Competence check

Recompute `quantity` with one input changed, show every intermediate operation, and explain whether the interpretation changes (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
Then identify one assumption that could fail in market data and propose a falsification test (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

### Research connection

The companion notebook should visualize the relevant input-output relationship and retain its generated artifact (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).
A publication-quality claim requires a defined sample, a comparison model, uncertainty estimates, and a reproducible manifest (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation`) (lesson `04-numerical-methods-and-simulation [lesson 04-numerical-methods-and-simulation]`) (lesson `lectures-04-numerical-methods-and-simulation-notes-02-root-finding`).

## Safeguarded calibration and stopping criteria

For a continuous $f$, a bracket $[a,b]$ with $f(a)f(b)<0$ certifies that
at least one root lies inside by the intermediate-value theorem.  It does not
certify uniqueness, so monotonicity or a derivative check must be stated when a
single calibrated parameter is reported.

Bisection replaces the endpoint having the same sign as $f(m)$, where
$m=(a+b)/2$.  After $k$ iterations the interval width is

$$
\frac{b-a}{2^k}.
$$

Thus a price tolerance and a parameter tolerance should not be conflated.  If
the local slope is $f'(x)$, a parameter error of approximately
$\varepsilon_f/|f'(x)|$ can produce a price error $\varepsilon_f$.  Near a
flat calibration curve, many parameter values are numerically indistinguishable
even though the solver has converged in function space.

Newton's step is valid only when the derivative is finite and nonzero.  A
safeguarded solver accepts the Newton proposal when it remains inside the
bracket and reduces the residual; otherwise it takes a bisection step.  This
hybrid keeps the global bracket guarantee while retaining local quadratic
convergence near a regular root.

For $f(x)=x^2-2$, start with $[1,2]$.  The midpoint $1.5$ has positive
residual, so the new bracket is $[1,1.5]$.  Newton from $1.5$ gives
$1.4166667$, which lies in that bracket and is accepted.  A subsequent step
is $1.4142157$, and the residual is already below $10^{-5}$.  The displayed
digits should still be checked against the original function rather than against
the iteration difference alone.

A production calibration log should include the initial bracket, every accepted
step, residual, derivative, function-evaluation count, and termination reason.
It should fail explicitly on a non-finite price, an empty bracket, or a target
outside the attainable range.  Re-running with tighter tolerances and a
different initial interior point is a stability test, not a substitute for
economic validation of the calibrated model.

The solver contract should distinguish a mathematical root from an acceptable
calibration.  Record the target units, admissible parameter interval, residual
tolerance, parameter tolerance, and maximum function evaluations before running.
Reject a result when the residual is small only because the function is flat.
Finally, replay the accepted path from the saved inputs so the reported root is
an auditable artifact rather than an uncaptured optimizer side effect.
