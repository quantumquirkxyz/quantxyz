# 9.1 OLS, Gauss–Markov, and Newey–West

## Intuition

OLS estimates a linear conditional mean. In a trading study, the coefficient is an estimated association, not proof of a causal or profitable signal. Serial correlation and changing volatility affect the uncertainty attached to that coefficient.

## Definition and assumptions

For observations $x_i,y_i$, the model is
$y_i = \beta_0 + \beta_1x_i + \varepsilon_i.$
OLS chooses $\hat\beta$ to minimize $\sum_i(y_i-x_i^\top\beta)^2$. The Gauss–Markov result requires a correctly specified linear conditional mean, finite second moments, full column rank, and zero conditional mean errors. Homoskedasticity is not needed for unbiasedness, but it is needed for the textbook variance formula.

## Full derivation

Use $x=(1,2,3)$ and $y=(2,4,5)$, with an intercept. Then

$$
X=\begin{bmatrix}1&1\1&2\1&3\end{bmatrix},
\quad
X^\top X=\begin{bmatrix}3&6\6&14\end{bmatrix},
\quad
X^\top y=\begin{bmatrix}11\25\end{bmatrix}.
$$

The determinant is $3\cdot14-6\cdot6=6$, so
$(X^\top X)^{-1}=\frac{1}{6}\begin{bmatrix}14&-6\-6&3\end{bmatrix}.$
Therefore

$$
\hat\beta=(X^\top X)^{-1}X^\top y
=\frac{1}{6}\begin{bmatrix}14(11)-6(25)\-6(11)+3(25)\end{bmatrix}
=\begin{bmatrix} -\frac{1}{3}\ \frac{3}{2}\end{bmatrix}.
$$

The fitted values are $7/6,,8/3,,25/6$, and the residuals are $5/6,,4/3,,-5/6$.

Newey–West replaces the iid covariance estimate with a weighted sum of lagged residual products:

$$
\widehat{\Omega}
=\Gamma_0+\sum_{\ell=1}^{L}
\left(1-\frac{\ell}{L+1}\right)(\Gamma_\ell+\Gamma_\ell^\top).
$$

The Bartlett weight at $L=2$ is $1-1/3=2/3$ for lag one and $1-2/3=1/3$ for lag two.

## Python parity check

~~~python
import numpy as np

X = np.array([[1.0, 1.0], [1.0, 2.0], [1.0, 3.0]])
y = np.array([2.0, 4.0, 5.0])
beta = np.linalg.solve(X.T @ X, X.T @ y)
np.testing.assert_allclose(beta, [-1 / 3, 3 / 2])
~~~

## Interpretation and limits

A low residual sum of squares does not establish an out-of-sample relation. Select the lag rule before inspecting test results, use point-in-time features, and report a coefficient interval robust to dependence.

## Competence check

Derive the two-by-two inverse above by multiplying it by $X^\top X$, then explain why a Newey–West standard error can exceed the iid standard error.

## Beginner bridge for 9.1 OLS, Gauss–Markov, and Newey–West

The lesson on 9 1 ols gauss markov and newey west asks which observable or state variable is being measured.
For 9 1 ols gauss markov and newey west, a number without a unit, timestamp, and information boundary is not
an auditable result. The first reading of 9 1 ols gauss markov and newey west should be conceptual rather than formula-first.

### Dependency map

```mermaid
flowchart LR
    A[Inputs for 9 1 ols gauss markov and newey west] --> B[Definition]
    B --> C[Calculation]
    C --> D[Diagnostic]
```

For 9 1 ols gauss markov and newey west, identify the input, the transformation, the output, and the failure
condition before choosing a library function. This ordering keeps the numerical answer for 9 1 ols gauss markov and newey west connected to the research question.

### Numerical bridge

For 9 1 ols gauss markov and newey west, use a reference input of 2 units and a perturbed input of 3 units.
The absolute change for 9 1 ols gauss markov and newey west is one unit, while the relative change is $1/2=0.5000$.
For 9 1 ols gauss markov and newey west, this distinction matters whenever scale or units affect interpretation.

For 9 1 ols gauss markov and newey west, the hand calculation is

$$
\Delta x=(3)-2=1.
$$

For 9 1 ols gauss markov and newey west, the limiting case is obtained by setting the perturbation to zero.
The expected output for 9 1 ols gauss markov and newey west is unchanged; a failing boundary test indicates a sign, indexing, or convention error.

### Assumption ledger

For 9 1 ols gauss markov and newey west, record the sampling frequency and timezone before calculating.
For 9 1 ols gauss markov and newey west, record whether observations are synthetic, historical, or live.
For 9 1 ols gauss markov and newey west, state whether parameters are known, estimated, or calibrated.
For 9 1 ols gauss markov and newey west, state which data were available at the decision timestamp.
For 9 1 ols gauss markov and newey west, declare the currency, unit scale, and annualization convention.
For 9 1 ols gauss markov and newey west, distinguish a conditional model statement from an empirical claim.
For 9 1 ols gauss markov and newey west, write the boundary case that should be true at zero exposure.
For 9 1 ols gauss markov and newey west, write the perturbation whose direction has a known interpretation.
For 9 1 ols gauss markov and newey west, store the configuration and random seed when randomness is used.
For 9 1 ols gauss markov and newey west, state the condition under which the calculation must be rejected.

### Diagnostic table

| Diagnostic | Question for 9 1 ols gauss markov and newey west | Failure signal | 9 1 ols gauss markov and newey west |
|---|---|---|
| Units | Do all terms use the same unit? | Addition or comparison is meaningless | 9 1 ols gauss markov and newey west |
| Time | Is the timestamp convention explicit? | Look-ahead or stale data | 9 1 ols gauss markov and newey west |
| Boundary | Does zero exposure have a known result? | Sign or indexing error | 9 1 ols gauss markov and newey west |
| Sensitivity | Does a one-unit perturbation move the output as expected? | Wrong derivative or convention | 9 1 ols gauss markov and newey west |
| Reproduction | Can a clean run recover the displayed number? | Hidden state or rounding drift | 9 1 ols gauss markov and newey west |

### Implementation bridge

For 9 1 ols gauss markov and newey west, connect the equation to the matching function under `src/quantxyz/`.
For 9 1 ols gauss markov and newey west, test one analytical value and one invalid input. For 9 1 ols gauss markov and newey west, compare
the library output with an independently written reference, not a copied expression.
For 9 1 ols gauss markov and newey west, report absolute and relative error separately because a small absolute
error can be large relative to a tail quantity.

### Falsification and limitations

For 9 1 ols gauss markov and newey west, a plausible result can still fail because the sample was revised after
the decision time. For 9 1 ols gauss markov and newey west, dependence can invalidate an independent-error
formula. For 9 1 ols gauss markov and newey west, omitted fees or constraints can reverse an economic conclusion.
For 9 1 ols gauss markov and newey west, a calibrated parameter can fit the sample while failing out of sample.
For 9 1 ols gauss markov and newey west, synthetic data can verify a code path but cannot prove a market edge.
For 9 1 ols gauss markov and newey west, sensitivity analysis should include a regime where the assumptions
are intentionally violated. For 9 1 ols gauss markov and newey west, preserve the failed run in the research
record rather than replacing it with a more convenient output.

### Practice

For 9 1 ols gauss markov and newey west, recompute the example after increasing the reference input by 10%.
For 9 1 ols gauss markov and newey west, explain whether the absolute and relative conclusions agree. For
9 1 ols gauss markov and newey west, add a test for the zero-input boundary and one test for a non-finite value.
For 9 1 ols gauss markov and newey west, finish with one sentence describing what this note does not prove.

## Additional worked checks for 9.1 OLS, Gauss–Markov, and Newey–West

For 9 1 ols gauss markov and newey west, calculate the output with the reference input and write the unit beside the result.
For 9 1 ols gauss markov and newey west, repeat the calculation after increasing the first input by one percent.
For 9 1 ols gauss markov and newey west, compare the absolute response with the response measured in relative units.
For 9 1 ols gauss markov and newey west, identify the parameter that controls scale and the parameter that controls direction.
For 9 1 ols gauss markov and newey west, state whether the displayed result is exact, estimated, asymptotic, or simulated.
For 9 1 ols gauss markov and newey west, verify that the data timestamp precedes the decision timestamp.
For 9 1 ols gauss markov and newey west, test a zero-exposure case and record the expected limiting value.
For 9 1 ols gauss markov and newey west, test a negative or invalid input and require an explicit failure.
For 9 1 ols gauss markov and newey west, inspect whether rounding changes the sign of the final quantity.
For 9 1 ols gauss markov and newey west, preserve the unrounded intermediate value in the notebook output.
For 9 1 ols gauss markov and newey west, compare the implementation with a second independently written calculation.
For 9 1 ols gauss markov and newey west, report the tolerance before comparing floating-point values.
For 9 1 ols gauss markov and newey west, record the random seed only when a random draw is actually used.
For 9 1 ols gauss markov and newey west, document the sample frequency and timezone in the experiment metadata.
For 9 1 ols gauss markov and newey west, distinguish a model assumption from a fact observed in data.
For 9 1 ols gauss markov and newey west, explain which failure mode would make the formula economically misleading.
For 9 1 ols gauss markov and newey west, add a sensitivity row for a small positive perturbation.
For 9 1 ols gauss markov and newey west, add a sensitivity row for a small negative perturbation.
For 9 1 ols gauss markov and newey west, verify that units remain consistent after annualization or rescaling.
For 9 1 ols gauss markov and newey west, state whether dependence between observations changes the uncertainty calculation.
For 9 1 ols gauss markov and newey west, identify a possible look-ahead path and the timestamp check that blocks it.
For 9 1 ols gauss markov and newey west, identify a possible survivorship path and the universe check that blocks it.
For 9 1 ols gauss markov and newey west, state what synthetic data can test and what it cannot establish.
For 9 1 ols gauss markov and newey west, connect the derivation to the smallest reusable function in `src/quantxyz/`.
For 9 1 ols gauss markov and newey west, write one unit test for a known analytical value.
For 9 1 ols gauss markov and newey west, write one invariant test for a boundary or conservation relationship.
For 9 1 ols gauss markov and newey west, write one negative test for malformed input.
For 9 1 ols gauss markov and newey west, store the configuration hash beside the output artifact.
For 9 1 ols gauss markov and newey west, reproduce the calculation from a clean checkout before interpreting it.
For 9 1 ols gauss markov and newey west, finish by stating the evidence threshold required for a stronger claim.
